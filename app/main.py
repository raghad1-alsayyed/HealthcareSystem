from fastapi import FastAPI
from app.patients.router import router as patients_router
from app.pharmacy.router import router as pharmacy_router
from app.appointments.router import router as appointments_router

app = FastAPI(title="Healthcare API")

app.include_router(patients_router, prefix="/api/patients", tags=["patients"])
app.include_router(pharmacy_router, prefix="/api/pharmacy", tags=["pharmacy"])
app.include_router(appointments_router, prefix="/api/appontments", tags=["Appointments"])

@app.get("/")
def root():
    return {"message": "Healthcare API is running"}
