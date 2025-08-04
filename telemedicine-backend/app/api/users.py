from fastapi import APIRouter, Depends, HTTPException
from app.schemas import UserCreate, UserLogin, UserOut
from app.core.security import hash_password, verify_password, create_access_token
from app.core.database import get_db

router = APIRouter()

@router.post("/register", response_model=UserOut)
def register_user(user: UserCreate, db = Depends(get_db)):
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE email = ?", (user.email,))
    if cursor.fetchone():
        raise HTTPException(400, "Email already registered")

    hashed = hash_password(user.password)
    cursor.execute(
        "INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)",
        (user.name, user.email, hashed, user.role)
    )
    db.commit()
    user_id = cursor.lastrowid
    return {**user.dict(exclude={"password"}), "id": user_id}

@router.post("/login")
def login_user(user: UserLogin, db = Depends(get_db)):
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE email = ?", (user.email,))
    db_user = cursor.fetchone()
    if not db_user or not verify_password(user.password, db_user["password_hash"]):
        raise HTTPException(401, "Invalid credentials")

    token = create_access_token({"sub": db_user["email"]})
    return {"access_token": token, "token_type": "bearer"}
