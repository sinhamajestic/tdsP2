import requests
import os
from langchain_core.tools import tool

@tool
def download_file(url: str) -> str:
    """
    Downloads a file from a given URL and saves it to the LLMFiles directory.
    Returns the path to the saved file.
    """
    try:
        # Create directory if it doesn't exist
        save_dir = "LLMFiles"
        os.makedirs(save_dir, exist_ok=True)
        
        # Extract filename from URL or use a default
        filename = url.split("/")[-1].split("?")[0]
        if not filename:
            filename = "downloaded_file"
            
        save_path = os.path.join(save_dir, filename)
        
        response = requests.get(url, stream=True)
        response.raise_for_status()
        
        with open(save_path, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
                
        return f"File downloaded successfully to: {save_path}"
    except Exception as e:
        return f"Error downloading file: {str(e)}"