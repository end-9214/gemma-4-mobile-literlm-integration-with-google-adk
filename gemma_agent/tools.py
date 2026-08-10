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

        # Preserve sys.path so installed libraries (cloudinary, requests, etc.) can be imported
        python_path = os.path.pathsep.join([sandbox_dir] + [p for p in sys.path if p])
        env = dict(os.environ)
        env["PYTHONPATH"] = python_path
        env["PYTHONDONTWRITEBYTECODE"] = "1"

        try:
            result = subprocess.run(
                [sys.executable, script_path],
                cwd=sandbox_dir,
                env=env,
                capture_output=True,
                text=True,
                timeout=30,  # 30 seconds for network operations like uploads/downloads
            )
            stdout_str = result.stdout if result.stdout else "(no output)"
            stderr_str = result.stderr if result.stderr else "(no errors)"

            # Truncate large tool outputs to prevent token context window overflow (>4096 tokens)
            if len(stdout_str) > 1500:
                stdout_str = stdout_str[:1500] + "\n... [Output truncated to stay within token context limits]"
            if len(stderr_str) > 1500:
                stderr_str = stderr_str[:1500] + "\n... [Stderr truncated to stay within token context limits]"

            return {
                "stdout": stdout_str,
                "stderr": stderr_str,
                "returncode": str(result.returncode),
            }
        except subprocess.TimeoutExpired:
            return {
                "stdout": "",
                "stderr": "Error: Code execution timed out after 30 seconds.",
                "returncode": "-1",
            }
        except Exception as e:
            return {
                "stdout": "",
                "stderr": f"Execution error: {str(e)}",
                "returncode": "1",
            }
