from fastapi import FastAPI
from database import engine, Base
from routes import auth, query

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FastAPI Ollama Project",
    description="User Auth + Ollama Query API",
    version="1.0.0"
)

app.include_router(auth.router)
app.include_router(query.router)

@app.get("/")
def root():
    return {"message": "Welcome to FastAPI Ollama Project!"}