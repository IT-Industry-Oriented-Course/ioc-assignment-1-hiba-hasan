import os
import json
from dotenv import load_dotenv
from huggingface_hub import InferenceClient
from datetime import datetime, date

from schemas import AgentResponse
from healthcare_apis import *
from logger import AuditLogger

load_dotenv()

def safe_json(obj):
    if isinstance(obj, dict):
        return {k: safe_json(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [safe_json(v) for v in obj]
    if isinstance(obj, (datetime, date)):
        return obj.isoformat()
    return obj

def extract_json(text: str):
    start = text.index("{")
    end = text.rindex("}") + 1
    return json.loads(text[start:end])

class ClinicalWorkflowAgent:
    MEDICAL_KEYWORDS = {
        "diagnose", "treatment", "prescribe",
        "medicine", "symptom", "cure"
    }

    def __init__(self, dry_run=False):
        self.dry_run = dry_run
        self.logger = AuditLogger()
        self.llm = InferenceClient(token=os.getenv("HF_API_TOKEN"))

    def _medical_guard(self, text):
        if any(w in text.lower() for w in self.MEDICAL_KEYWORDS):
            return True
        return False

    def _extract_intents(self, request: str):
        prompt = f"""
You are a healthcare workflow intent extractor.

Return ONLY valid JSON.

Supported intents:
search_patient, check_insurance, find_slots, book_appointment, get_appointment

JSON format:
{{
  "intents": [
    {{
      "intent": "",
      "patient_name": null,
      "patient_id": null,
      "specialty": null,
      "slot_id": null,
      "appointment_id": null
    }}
  ]
}}

User request:
{request}
"""

        response = self.llm.chat_completion(
            model="mistralai/Mistral-7B-Instruct-v0.2",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=512
        )

        return extract_json(response.choices[0].message.content)["intents"]

    def _execute(self, intent):
        if intent["intent"] == "search_patient":
            return search_patient(intent["patient_name"])

        if intent["intent"] == "check_insurance":
            return check_insurance_eligibility(
                intent.get("patient_id"),
                intent.get("patient_name"),
                intent.get("specialty")
            )

        if intent["intent"] == "find_slots":
            return find_available_slots(intent.get("specialty"))

        if intent["intent"] == "book_appointment":
            return book_appointment(
                intent.get("patient_id", "PAT101"),
                intent.get("slot_id", "SLOT1"),
                "Booked via agent"
            )

        if intent["intent"] == "get_appointment":
            return get_appointment(intent.get("appointment_id"))

        raise ValueError("Unknown intent")

    def process_request(self, request: str):
        if self._medical_guard(request):
            audit_id = self.logger.log_action(
                "safety_check", "medical_guard", {"request": request}, success=False
            )
            return AgentResponse(
                success=False,
                action_taken="Rejected",
                data=None,
                warnings=["Medical advice is not allowed"],
                errors=["Safety violation"],
                audit_id=audit_id
            ).model_dump()

        intents = self._extract_intents(request)
        steps = []

        for i in intents:
            out = self._execute(i)
            steps.append({"intent": i["intent"], "output": safe_json(out)})

        audit_id = self.logger.log_action(
            "agent_execution",
            "process_request",
            {"request": request},
            steps,
            success=True
        )

        return AgentResponse(
            success=True,
            action_taken="Completed",
            data={"steps": steps},
            warnings=[],
            errors=[],
            audit_id=audit_id
        ).model_dump()
