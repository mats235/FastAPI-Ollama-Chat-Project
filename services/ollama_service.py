import ollama
from dotenv import load_dotenv
import os

load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL")
MODEL_NAME = "llama3.1:8b"

def get_ollama_response(query : str):
    try :
        response = ollama.chat( model = MODEL_NAME, messages = [{"role" : "user", "content" : query}])
        return response["message"]["content"], None

    except Exception as e:
        return None, f"Ollama error: {str(e)}"
        