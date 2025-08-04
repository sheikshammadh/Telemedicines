from sqlite3 import Connection
from app.schemas import UserCreate, UserUpdate, AppointmentCreate, AppointmentUpdate
from app.core.security import hash_password
from typing import Optional

# ------------------ USER FUNCTIONS ------------------

def create_user(db: Connection, user: UserCreate):
    cursor = db.cursor()
    hashed_password = hash_password(user.password)
    cursor.execute(
        "INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)",
        (user.name, user.email, hashed_password, user.role)
    )
    db.commit()
    user_id = cursor.lastrowid
    return {**user.dict(exclude={"password"}), "id": user_id}

def get_user(db: Connection, user_id: int):
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    row = cursor.fetchone()
    return dict(row) if row else None

def get_user_by_email(db: Connection, email: str):
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    row = cursor.fetchone()
    return dict(row) if row else None

def update_user(db: Connection, user_id: int, user: UserUpdate):
    fields = user.dict(exclude_unset=True)
    if not fields:
        return get_user(db, user_id)
    keys = list(fields.keys())
    values = list(fields.values())
    query = "UPDATE users SET " + ", ".join(f"{k}=?" for k in keys) + " WHERE id=?"
    cursor = db.cursor()
    cursor.execute(query, values + [user_id])
    db.commit()
    return get_user(db, user_id)

def delete_user(db: Connection, user_id: int):
    user = get_user(db, user_id)
    if user:
        cursor = db.cursor()
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
        db.commit()
    return user

# --------------- APPOINTMENT FUNCTIONS ----------------

def create_appointment(db: Connection, appointment: AppointmentCreate):
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO appointments (patient_id, doctor_id, status, timestamp) VALUES (?, ?, ?, ?)",
        (appointment.patient_id, appointment.doctor_id, appointment.status, appointment.timestamp.isoformat())
    )
    db.commit()
    appt_id = cursor.lastrowid
    return {**appointment.dict(), "id": appt_id}

def get_appointment(db: Connection, appointment_id: int):
    cursor = db.cursor()
    cursor.execute("SELECT * FROM appointments WHERE id = ?", (appointment_id,))
    row = cursor.fetchone()
    return dict(row) if row else None

def update_appointment(db: Connection, appointment_id: int, appointment: AppointmentUpdate):
    fields = appointment.dict(exclude_unset=True)
    if not fields:
        return get_appointment(db, appointment_id)
    keys = list(fields.keys())
    values = list(fields.values())
    query = "UPDATE appointments SET " + ", ".join(f"{k}=?" for k in keys) + " WHERE id=?"
    cursor = db.cursor()
    cursor.execute(query, values + [appointment_id])
    db.commit()
    return get_appointment(db, appointment_id)

def delete_appointment(db: Connection, appointment_id: int):
    appt = get_appointment(db, appointment_id)
    if appt:
        cursor = db.cursor()
        cursor.execute("DELETE FROM appointments WHERE id = ?", (appointment_id,))
        db.commit()
    return appt

def get_appointments_by_user(db: Connection, user_id: int):
    cursor = db.cursor()
    cursor.execute(
        "SELECT * FROM appointments WHERE patient_id = ? OR doctor_id = ?",
        (user_id, user_id)
    )
    rows = cursor.fetchall()
    return [dict(row) for row in rows]
