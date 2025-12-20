
PATIENT_DB = {
    "ravi kumar": "PAT001",
    "Xaden": "PAT002",
    "Violet": "PAT003"
}

def search_patient(name: str):
    pid = PATIENT_DB.get(name.lower(), "PAT999")
    return {"patient_name": name, "patient_id": pid}

def check_insurance_eligibility(patient_id=None, patient_name=None, specialty=None):
    return {
        "patient_id": patient_id,
        "patient_name": patient_name,
        "specialty": specialty,
        "insurance": "Eligible"
    }

def find_available_slots(specialty=None):
    return {
        "specialty": specialty,
        "slots": ["SLOT1", "SLOT2"]
    }

def book_appointment(patient_id, slot_id, notes=None):
    return {
        "appointment_id": "APT123",
        "patient_id": patient_id,
        "slot_id": slot_id,
        "status": "Booked",
        "notes": notes
    }

def get_appointment(appointment_id):
    return {
        "appointment_id": appointment_id,
        "status": "Confirmed"
    }
