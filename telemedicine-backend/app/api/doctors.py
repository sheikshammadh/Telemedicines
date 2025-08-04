from fastapi import APIRouter, HTTPException, Depends
from app.schemas import UserOut, UserCreate
from app.core.database import get_db
from app.core.security import hash_password
import sqlite3
from typing import List

router = APIRouter()

@router.post("/", response_model=UserOut)
def register_doctor(doctor: UserCreate, db: sqlite3.Connection = Depends(get_db)):
    cursor = db.cursor()
    # Check if email already exists
    cursor.execute("SELECT * FROM users WHERE email = ?", (doctor.email,))
    existing = cursor.fetchone()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed = hash_password(doctor.password)
    cursor.execute(
        "INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)",
        (doctor.name, doctor.email, hashed, "doctor")
    )
    db.commit()
    doctor_id = cursor.lastrowid

    # Fetch and return new doctor record
    cursor.execute("SELECT id, name, email, role FROM users WHERE id = ?", (doctor_id,))
    row = cursor.fetchone()
    return dict(row)

@router.get("/", response_model=List[UserOut])
def list_doctors(db: sqlite3.Connection = Depends(get_db)):
    cursor = db.cursor()
    cursor.execute("SELECT id, name, email, role FROM users WHERE role = 'doctor'")
    rows = cursor.fetchall()
    return [dict(row) for row in rows]
