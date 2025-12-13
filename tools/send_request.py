import requests
import json
from langchain_core.tools import tool

@tool
def post_request(url: str, data: dict) -> str:
    """
    Sends a POST request to the specified URL with the provided JSON data.
    Useful for submitting answers to the quiz endpoint.
    """
    try:
        headers = {'Content-Type': 'application/json'}
        response = requests.post(url, json=data, headers=headers)
        
        try:
            # Try to parse JSON response
            return json.dumps(response.json(), indent=2)
        except:
            # Fallback to text if not JSON
            return f"Status Code: {response.status_code}\nResponse: {response.text}"
            
    except Exception as e:
        return f"Error sending request: {str(e)}"