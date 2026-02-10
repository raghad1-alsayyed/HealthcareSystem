from fastapi import APIRouter

router = APIRouter()

patients = [
    {"id": 1, "name": "AhmadAli", "national_id": "123456"}
]

@router.get("/")
def get_patients():
    return patients

@router.post("/")
def add_patient(patient: dict):
    patient["id"] = len(patients) + 1
    patients.append(patient)
    return patient
