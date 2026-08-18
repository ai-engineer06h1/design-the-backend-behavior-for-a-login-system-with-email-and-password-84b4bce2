import os
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, EmailStr
from sqlalchemy import create_engine, Column, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
import bcrypt
import smtplib

app = FastAPI()

DATABASE_URL = os.environ['DATABASE_URL']

# Database setup
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    email = Column(String, primary_key=True, index=True)
    password_hash = Column(String)

Base.metadata.create_all(bind=engine)

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class PasswordResetRequest(BaseModel):
    email: EmailStr

@app.post("/api/login")
async def login(request: LoginRequest, db: Session = Depends(SessionLocal)):
    user = db.query(User).filter(User.email == request.email).first()
    if not user or not bcrypt.checkpw(request.password.encode('utf-8'), user.password_hash.encode('utf-8')):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    return {"message": "Login successful"}

@app.post("/api/password-reset")
async def password_reset(request: PasswordResetRequest):
    db = SessionLocal()
    user = db.query(User).filter(User.email == request.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    # Simulate sending email (implement actual sending logic)
    try:
        send_reset_email(user.email)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error sending password reset email")
    return {"message": "Password reset email sent! Check your inbox."}

def send_reset_email(email: str):
    smtp_server = os.environ['EMAIL_HOST']
    port = int(os.environ['EMAIL_PORT'])
    sender_email = os.environ['EMAIL_HOST_USER']
    password = os.environ['EMAIL_HOST_PASSWORD']
    subject = "Password Reset Request"
    body = "Please click the link to reset your password."
    message = f"Subject: {subject}\n\n{body}"

    with smtplib.SMTP(smtp_server, port) as server:
        server.starttls()
        server.login(sender_email, password)
        server.sendmail(sender_email, email, message)