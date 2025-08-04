from fastapi import APIRouter, Depends
from app.schemas import AppointmentCreate, AppointmentOut
from app.core.database import get_db

router = APIRouter()

@router.post("/", response_model=AppointmentOut)
def create_appointment(appt: AppointmentCreate, db = Depends(get_db)):
    cursor = db.cursor()
    cursor.execute("""
        INSERT INTO appointments (patient_id, doctor_id, status, timestamp)
        VALUES (?, ?, ?, ?)
    """, (appt.patient_id, appt.doctor_id, appt.status, appt.timestamp))
    db.commit()
    appt_id = cursor.lastrowid
    return {**appt.dict(), "id": appt_id}

@router.get("/", response_model=list[AppointmentOut])
def list_appointments(db = Depends(get_db)):
    cursor = db.cursor()
    cursor.execute("SELECT * FROM appointments")
    return [dict(row) for row in cursor.fetchall()]
