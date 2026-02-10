from fastapi import APIRouter

router = APIRouter()

appointments = [
    {"id": 1, "patient_id": 1, "date": "2026-02-20"}
]


@router.get("/")
def get_appointments():
    return appointments

@router.post("/")
def add_appointment(appo: dict):
    appo["id"] = len(appointments) + 1
    appointments.append(appo)
    return appo
