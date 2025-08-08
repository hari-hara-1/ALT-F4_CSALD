import os
import subprocess
import sys

def main():
    script_path = os.path.join(os.path.dirname(__file__), "streamlitfrontend.py")
    subprocess.run([sys.executable, "-m", "streamlit", "run", script_path])

if __name__ == "__main__":
    main()