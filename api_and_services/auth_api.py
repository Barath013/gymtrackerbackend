from fastapi import APIRouter,Header
from database.db import db
from .auth_services import (
    signup_auth,
    login_auth,
    SignUpService,
    LoginServices,
    verify_token,
)

router = APIRouter()

@router.post("/signup")
async def signup(user:signup_auth):
    obj = SignUpService(user.username,user.email,user.pw)
    return await obj.Signup()

@router.post("/login")
async def login(user:login_auth):
    obj = LoginServices(user.email,user.pw)
    return await obj.FindUser()
