from pydantic import BaseModel


class signup_auth(BaseModel):
    username : str
    email : str
    pw : str

class login_auth(BaseModel):
    email : str
    pw : str

from database.db import db
from settings.settings import SECRET_KEY,ALGORITHM
from jose import jwt

async def generate_token(id):
    token = jwt.encode({"token_id":id},SECRET_KEY,algorithm=ALGORITHM)
    return token

async def verify_token(token):
    payload = jwt.decode(token,SECRET_KEY,algorithms=ALGORITHM)
    return payload["token_id"]

import bcrypt

class SignUpService:
    def __init__(self,name,email,pw):
        self.name = name
        self.pw = pw
        self.email = email
    async def IsEmailExist(self):
        return True if await db.user.find_one({"email":self.email}) else False
    async def HashPw(self):
        hashed_pw = bcrypt.hashpw(self.pw.encode(),bcrypt.gensalt())
        self.hashed_pw = hashed_pw.decode()
    async def CreateUser(self):
        count = await db.user.count_documents({})
        await db.user.insert_one({"name":self.name,"email":self.email,"password":self.hashed_pw})
    async def Signup(self):
        if await self.IsEmailExist() == False:
            await self.HashPw()
            await self.CreateUser()
            return "succesfully signed up"
        else:
            return "email already exist"
class LoginServices:
    def __init__(self,email,pw):
        self.email = email
        self.pw = pw
    async def FindUser(self):
        user = await db.user.find_one({"email":self.email})
        if user != None:
            stored_hash = user["password"]
            if bcrypt.checkpw(self.pw.encode(),stored_hash.encode()):
                self.token = await generate_token(str(user["_id"]))
                return self.token
            else:
                return "invalid password"
        else:
            return "No account exist in this email"
    
    

