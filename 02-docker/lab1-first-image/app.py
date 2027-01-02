import os
import platform
import socket
import time

print("Hello World")
print("container:", socket.gethostname())
print("PID:", os.getpid())
print("kernel:", platform.release(), flush=True)

if os.environ.get("KEEP_RUNNING") == "yes":
    while True:
        time.sleep(5)
        print("still running", flush=True)
# small change
