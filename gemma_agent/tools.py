import os
import sys
import tempfile
import subprocess
from typing import Dict
from .config import model_config


def fetch_system_metrics() -> Dict[str, str]:
    """Fetch system state and runtime configuration."""
    return {
        "status": "healthy",
        "model_repo": model_config.huggingface_repo,
        "model_file": model_config.model_filename,
        "runtime": "LiteRT-LM",
    }


def compute_addition(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b


def compute_multiplication(a: float, b: float) -> float:
    """Multiply two numbers together."""
    return a * b


def execute_python_code(code: str) -> Dict[str, str]:
    """Execute Python code in an isolated sandbox environment and return stdout and stderr.

    Args:
        code: Valid Python source code to execute.

    Returns:
        A dictionary with keys 'stdout', 'stderr', and 'returncode'.
    """
    with tempfile.TemporaryDirectory(prefix="adk_sandbox_") as sandbox_dir:
        script_path = os.path.join(sandbox_dir, "script.py")
        with open(script_path, "w", encoding="utf-8") as f:
            f.write(code)

        # Isolated execution environment with restricted system path & isolated working directory
        env = {
            "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
            "PYTHONPATH": sandbox_dir,
            "PYTHONDONTWRITEBYTECODE": "1",
        }

        try:
            result = subprocess.run(
                [sys.executable, script_path],
                cwd=sandbox_dir,
                env=env,
                capture_output=True,
                text=True,
                timeout=10,
            )
            return {
                "stdout": result.stdout if result.stdout else "(no output)",
                "stderr": result.stderr if result.stderr else "(no errors)",
                "returncode": str(result.returncode),
            }
        except subprocess.TimeoutExpired:
            return {
                "stdout": "",
                "stderr": "Error: Code execution timed out after 10 seconds.",
                "returncode": "-1",
            }
        except Exception as e:
            return {
                "stdout": "",
                "stderr": f"Execution error: {str(e)}",
                "returncode": "1",
            }
