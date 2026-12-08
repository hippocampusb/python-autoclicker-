import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

APP = Path(__file__).with_name("autoclicker.py")
DEPENDENCIES = ["pynput"]


def main():
    if not APP.exists():
        sys.exit(f"Cannot find {APP}")

    env_dir = Path(tempfile.mkdtemp(prefix="autoclicker_env_"))
    try:
        print("Setting up temporary environment...")
        subprocess.check_call([sys.executable, "-m", "venv", str(env_dir)])

        py = env_dir / ("Scripts/python.exe" if os.name == "nt" else "bin/python")

        print("Installing dependencies...")
        subprocess.check_call(
            [str(py), "-m", "pip", "install", "--quiet", *DEPENDENCIES]
        )

        print("Starting autoclicker...")
        subprocess.call([str(py), str(APP)])
    except subprocess.CalledProcessError as e:
        print(f"Setup failed: {e}\nCheck your internet connection.")
    except KeyboardInterrupt:
        pass
    finally:
        print("Cleaning up...")
        shutil.rmtree(env_dir, ignore_errors=True)


if __name__ == "__main__":
    main()