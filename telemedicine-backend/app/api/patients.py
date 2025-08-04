from fastapi import APIRouter, HTTPException, Depends
from app.schemas import UserOut, UserCreate
from app.core.database import get_db
from app.core.security import hash_password
import sqlite3
from typing import List

router = APIRouter()

@router.post("/", response_model=UserOut)
def register_patient(patient: UserCreate, db: sqlite3.Connection = Depends(get_db)):
    cursor = db.cursor()

    # Check if email already exists
    cursor.execute("SELECT * FROM users WHERE email = ?", (patient.email,))
    if cursor.fetchone():
        raise HTTPException(status_code=400, detail="Email already registered")

    # Insert new patient
    hashed = hash_password(patient.password)
    cursor.execute(
        "INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)",
        (patient.name, patient.email, hashed, "patient")
    )
    db.commit()
    patient_id = cursor.lastrowid

    # Fetch inserted patient
    cursor.execute("SELECT id, name, email, role FROM users WHERE id = ?", (patient_id,))
    row = cursor.fetchone()
    return dict(row)

@router.get("/", response_model=List[UserOut])
def list_patients(db: sqlite3.Connection = Depends(get_db)):
    cursor = db.cursor()
    cursor.execute("SELECT id, name, email, role FROM users WHERE role = 'patient'")
    rows = cursor.fetchall()
    return [dict(row) for row in rows]
