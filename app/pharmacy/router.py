from fastapi import APIRouter

router = APIRouter()

medicines = [
    {"id": 1, "name": "paracetamol", "quantity": 100}
]

@router.get("/")
def get_medicines():
    return medicines

@router.post("/")
def add_medicine(med: dict):
    med["id"] = len(medicines) + 1
    medicines.append(med)
    return med
