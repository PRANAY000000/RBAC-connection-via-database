from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm, HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Employee, Role
from pydantic import BaseModel
import os

app = FastAPI(title="JWT RBAC with MySQL")

JWT_SECRET = "supersecretjwtkey"
JWT_ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60
bearer_scheme = HTTPBearer(auto_error=False)

# ---------------- DB Dependency ----------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------------- Schemas ----------------
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_at: datetime

class TokenData(BaseModel):
    username: str
    roles: list[str] = []

# ---------------- Helpers ----------------
def authenticate_user(db: Session, username: str, password: str):
    user = db.query(Employee).filter(Employee.username == username).first()
    if not user or user.password != password:
        return None
    return user

def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    token = jwt.encode(to_encode, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return token, expire

def decode_token(token: str):
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return TokenData(username=payload.get("sub"), roles=payload.get("roles", []))
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

# ---------------- Dependencies ----------------
def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme), db: Session = Depends(get_db)):
    if not credentials:
        raise HTTPException(status_code=401, detail="Missing credentials")
    token_data = decode_token(credentials.credentials)
    user = db.query(Employee).filter(Employee.username == token_data.username).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user, token_data.roles

def require_role(role: str):
    def wrapper(dep=Depends(get_current_user)):
        user, roles = dep
        if role not in roles:
            raise HTTPException(status_code=403, detail=f"Forbidden: {role} required")
        return user
    return wrapper

# ---------------- Routes ----------------
@app.post("/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    roles = [r.role_name for r in user.roles]
    token_data = {"sub": user.username, "roles": roles}
    token, exp = create_access_token(token_data)
    return Token(access_token=token, expires_at=exp)

@app.get("/protected")
def protected_route(dep=Depends(get_current_user)):
    user, roles = dep
    return {"message": f"Hello {user.username}", "roles": roles}

@app.get("/admin")
def admin_route(user=Depends(require_role("manager"))):
    return {"message": f"Manager {user.username}, access granted!"}

@app.get("/debug/users")
def list_users(db: Session = Depends(get_db)):
    employees = db.query(Employee).all()
    return {
        e.username: [r.role_name for r in e.roles]
        for e in employees
    }
