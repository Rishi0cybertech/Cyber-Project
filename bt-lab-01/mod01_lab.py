import ipaddress
import re
import shutil
import subprocess
from typing import Any

# Run system commands safely using a list (no shell=True)
def _run_cmd(args: list[str], timeout: int = 10) -> tuple[bool, str, str]:
    try:
        completed = subprocess.run(
            args,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        ok = completed.returncode == 0
        return ok, completed.stdout.strip(), completed.stderr.strip()
    except FileNotFoundError:
        return False, "", f"Command not found: {args[0]}"
    except subprocess.TimeoutExpired:
        return False, "", f"Command timed out after {timeout}s: {' '.join(args)}"
    except OSError as exc:
        return False, "", f"OS error running {args[0]}: {exc}"
