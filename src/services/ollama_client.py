import requests
import os
import platform

class OllamaClient:
    def __init__(self, base_url="http://localhost:11434"):
        self.base_url = base_url

    def get_all_models(self):
        """Fetches all available models from Ollama."""
        response = requests.get(f"{self.base_url}/api/tags")
        response.raise_for_status()  # Raise an error for bad responses.
        return response.json()

    def start_model(self, model_name):
        """Starts a specified model by name."""
        load_model_url = f"{self.base_url}/api/generate"
        payload = {"model": model_name}
        headers = {"content-type": "application/json"}
        response = requests.post(load_model_url, json=payload, headers=headers)
        response.raise_for_status()  # Raise an error for bad responses.
        return response.json()

    def check_os_and_execute(self, command):
        """Executes a command based on the user's operating system."""
        if platform.system() == "Windows":
            os.system(f'start cmd /k "{command}"')
        elif platform.system() == "Linux":
            os.system(f'gnome-terminal -- {command}')
        elif platform.system() == "Darwin":  # macOS
            os.system(f'open -a Terminal "{command}"')
        else:
            raise OSError("Unsupported operating system")

    # Additional methods for tools can be added here as needed.