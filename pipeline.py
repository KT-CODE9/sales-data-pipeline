import subprocess
import sys

subprocess.run([sys.executable, "cleaning.py"], check=True)
subprocess.run([sys.executable, "load_mysql.py"], check=True)