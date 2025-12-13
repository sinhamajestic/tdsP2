import subprocess
import sys
from langchain_core.tools import tool

@tool
def add_dependencies(package_name: str) -> str:
    """
    Installs a Python package using pip (or uv).
    Use this if the code execution fails due to a missing module.
    """
    try:
        # Using uv if available, otherwise pip
        cmd = ["uv", "pip", "install", package_name]
        
        # Fallback check if uv is not in path, use standard pip
        try:
            subprocess.run(["uv", "--version"], check=True, capture_output=True)
        except (FileNotFoundError, subprocess.CalledProcessError):
            cmd = [sys.executable, "-m", "pip", "install", package_name]

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            return f"Successfully installed {package_name}"
        else:
            return f"Failed to install {package_name}.\nError: {result.stderr}"
    except Exception as e:
        return f"Error installing dependency: {str(e)}"