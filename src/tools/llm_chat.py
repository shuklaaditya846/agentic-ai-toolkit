from typing import List, Dict, Any
import requests
import json
from tools.tool_definitions import tool_definitions
from tools.tool_executer import ToolExecutor

class LLMChat:
    def __init__(self, model: str, base_url: str = "http://localhost:11434"):
        self.model = model
        self.base_url = base_url
        self.conversation_history = []
        self.tool_executor = ToolExecutor()


    def add_to_history(self, role: str, content: str):
        self.conversation_history.append({"role": role, "content": content})

    def get_chat_response(self, user_message: str) -> Dict[str, Any]:
        self.add_to_history("user", user_message)

        chat_payload = {
            "model": self.model,
            "messages": self.conversation_history,
            "stream": False,
            "tools": tool_definitions,
            "think": False
        }

        response = requests.post(f"{self.base_url}/api/chat", json=chat_payload)
        response_data = response.json()

        if "message" in response_data:
            assistant_message = response_data["message"]["content"]
            self.add_to_history("assistant", assistant_message)
            return response_data
        else:
            return {"error": "No response from the model"}

    def execute_tool(self, tool_name: str, args: Dict[str, Any]) -> Dict[str, Any]:
        # Implement tool execution logic based on the tool_name and args
        # We have to figure out tool name and implement custom methods for each tool
        # Get the method from ToolExecutor
        if hasattr(self.tool_executor, tool_name):
            method = getattr(self.tool_executor, tool_name)
            try:
                result = method(**args)
                return result
            except TypeError as e:
                return {"success": False, "error": f"Invalid arguments for {tool_name}: {str(e)}"}
        else:
            return {"success": False, "error": f"Tool '{tool_name}' not implemented"}

    def chat_with_tools(self, user_message: str) -> Dict[str, Any]:
        response = self.get_chat_response(user_message)

        if "tool_calls" in response["message"]:  # we already checked in above used method that "message" exists in response
            for tool_call in response["message"]["tool_calls"]:
                tool_name = tool_call.get("function").get("name")
                args = tool_call.get("function").get("arguments")
                tool_result = self.execute_tool(tool_name, args)

                # Add tool result to conversation history
                self.add_to_history("tool", json.dumps(tool_result))

        return response