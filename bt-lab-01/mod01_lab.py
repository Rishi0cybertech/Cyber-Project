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
def check_hypervisor() -> dict[str, Any]:
    """Check if VBoxManage is installed and return readiness + version info."""
    vbox_path = shutil.which("VBoxManage")
    if not vbox_path:
        return {
            "ready": False,
            "binary": None,
            "version": None,
            "detail": "VBoxManage not found in PATH. Install VirtualBox first.",
        }

    ok, stdout, stderr = _run_cmd([vbox_path, "--version"], timeout=5)
    if not ok:
        return {
            "ready": False,
            "binary": vbox_path,
            "version": None,
            "detail": stderr or "VBoxManage returned a non-zero exit code.",
        }

    return {
        "ready": True,
        "binary": vbox_path,
        "version": stdout.splitlines()[0] if stdout else "unknown",
        "detail": "VirtualBox CLI is ready.",
    }
    
