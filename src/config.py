import os

class Config:
    BASE_URL = "http://localhost:11434"
    API_VERSION = f"{BASE_URL}/api/version"
    GET_INSTALLED_MODELS = f"{BASE_URL}/api/tags"
    LOAD_MODEL_URL = f"{BASE_URL}/api/generate"
    CHAT_COMPLETION_URL = f"{BASE_URL}/api/chat"
    HEADERS = {"content-type": "application/json"}