from pydantic import BaseModel, EmailStr

class UserRegistration(BaseModel):
    name : str
    email : str
    password :str
    re_enter_password : str

class UserLogin(BaseModel):
    email: EmailStr
    password : str

class TokenResponse(BaseModel):
    access_token : str
    token_type : str

class QueryRequest(BaseModel):
    query : str

class QueryResponse(BaseModel):
    response : str


