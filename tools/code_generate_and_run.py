import subprocess
import sys
import os
from langchain_core.tools import tool

@tool
def run_code(code: str) -> str:
    """
    Executes the provided Python code string.
    Use this to perform data analysis, math, file processing, or running algorithms.
    The code should print the final answer or result to stdout.
    """
    # Ensure the workspace directory exists
    workspace_dir = "LLMFiles"
    os.makedirs(workspace_dir, exist_ok=True)
    
    script_path = os.path.join(workspace_dir, "temp_script.py")
    
    # Write the code to a file
    with open(script_path, "w", encoding="utf-8") as f:
        f.write(code)
    
    try:
        # Run the script in a separate process
        # We run it from the root directory but the script is in LLMFiles
        result = subprocess.run(
            [sys.executable, script_path],
            capture_output=True,
            text=True,
            cwd=workspace_dir,  # Run inside LLMFiles so it can find data files easily
            timeout=30  # Safety timeout
        )
        
        output = result.stdout
        error = result.stderr
        
        if result.returncode != 0:
            return f"Execution Failed:\nError: {error}\nOutput: {output}"
        
        return f"Execution Successful:\n{output}"
        
    except subprocess.TimeoutExpired:
        return "Error: Code execution timed out (limit: 30s)."
    except Exception as e:
        return f"Error executing code: {str(e)}"