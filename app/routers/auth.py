from fastapi import APIRouter, HTTPException, Depends
from app.models.schemas import LoginRequest, RegisterRequest
from app.services.auth_service import authenticate_user, register_user, create_token, set_active_token

router = APIRouter()

@router.post("/register")
async def register_route(req: RegisterRequest):
    try:
        success = register_user(req.username, req.password)
        if success:
            return {"success": True, "message": "User registered successfully"}
        else:
            raise HTTPException(status_code=400, detail="User already exists")
    except Exception as e:
        print(f"Error in /register: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/login")
async def login_route(req: LoginRequest):
    try:
        user = authenticate_user(req.username, req.password)
        if user:
            token = create_token()
            set_active_token(token, user["id"])
            return {
                "success": True,
                "token": token,
                "username": user["username"]
            }
        else:
            raise HTTPException(status_code=401, detail="Invalid credentials")
    except Exception as e:
        print(f"Error in /login: {e}")
        raise HTTPException(status_code=500, detail=str(e))