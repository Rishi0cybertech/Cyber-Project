import ipaddress
import re
import shutil
import subprocess
from typing import Any

#a function to run cmd commands for check the VM, without harming original cmd
def _run_cmd(args : lists[str],timeout : int 10) -> tuple [bool, str, str]:
  try : 
    completed = subprocess.run(
      args,
      capture_output = True,
      text = True,
      timeout = timeout
      check = False,
    )
    ok = completed.returncode == 0
        return ok, completed.stdout.strip(), completed.stderr.strip()
    except FileNotFoundError:
        return False, "", f"Command not found: {args[0]}"
    except subprocess.TimeoutExpired:
        return False, "", f"Command timed out after {timeout}s: {' '.join(args)}"
    except OSError as exc:
        return False, "", f"OS error running {args[0]}: {exc}"
