import socket
import urllib.request
import tkinter as tk
from tkinter import messagebox

def get_local_ips():
    ips = set()
    try:
        hostname = socket.gethostname()
        for info in socket.getaddrinfo(hostname, None, socket.AF_INET):
            ip = info[4][0]
            if not ip.startswith("127."):
                ips.add(ip)
    except:
        pass
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ips.add(s.getsockname()[0])
        s.close()
    except:
        pass
    return sorted(ips)

def get_external_ip():
    try:
        with urllib.request.urlopen("https://api.ipify.org", timeout=5) as r:
            return r.read().decode()
    except:
        return "не удалось получить"

local_ips = get_local_ips()
external = get_external_ip()

local_str = "\n".join(f"  {ip}" for ip in local_ips) if local_ips else "  не найдены"
message = f"Локальные IP:\n{local_str}\n\nВнешний IP:\n  {external}"

root = tk.Tk()
root.withdraw()
messagebox.showinfo("Мои IP адреса", message)
