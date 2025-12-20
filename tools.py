from langchain.tools import tool

PATIENT_DB = {
    "ravi kumar": "PAT001",
    "xaden": "PAT002",
    "violet": "PAT003"
}

@tool
def search_patient(name: str) -> str:
    """Search patient and return patient ID"""
    return PATIENT_DB.get(name.lower(), "PAT999")


@tool
def check_insurance(patient_id: str, specialty: str) -> str:
    """Check insurance eligibility"""
    return f"Insurance eligible for {patient_id} in {specialty}"


@tool
def find_slots(specialty: str) -> str:
    """Find available appointment slots"""
    return "SLOT1"


@tool
def book_appointment(patient_id: str, slot_id: str) -> str:
    """Book appointment"""
    return f"Appointment booked for {patient_id} at {slot_id}"
