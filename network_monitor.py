import tkinter as tk
import subprocess
import socket
from datetime import datetime

running = False
ping_count = 0

def ping_host():
    global running, ping_count

    if not running:
        return

    ips = ip_entry.get().split(",")

    ping_count += 1

    current_time = datetime.now().strftime("%H:%M:%S")

    status_text = f"Time: {current_time}\n\n"

    for ip in ips:

        ip = ip.strip()

        if not ip:
            continue

        # Ping Check
        result = subprocess.run(
            ["ping", "-n", "1", ip],
            capture_output=True,
            text=True
        )

        if result.returncode == 0:
            ping_status = "UP"
        else:
            ping_status = "DOWN"

        # Port 80 Check
        try:
            sock = socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            )

            sock.settimeout(2)

            port_result = sock.connect_ex(
                (ip, 80)
            )

            if port_result == 0:
                port_status = "OPEN"
            else:
                port_status = "CLOSED"

            sock.close()

        except:
            port_status = "ERROR"

        status_text += (
            f"{ip} | "
            f"Ping: {ping_status} | "
            f"Port 80: {port_status}\n"
        )

    status_label.config(
        text=status_text
    )

    count_label.config(
        text=f"Ping Count: {ping_count}"
    )

    root.after(5000, ping_host)

def start_monitoring():
    global running

    if not running:
        running = True
        ping_host()

def stop_monitoring():
    global running
    running = False

root = tk.Tk()
root.title("Network Monitor")
root.geometry("700x400")

tk.Label(
    root,
    text="Enter IP Addresses (Separate by Comma)"
).pack(pady=5)

ip_entry = tk.Entry(
    root,
    width=60
)
ip_entry.pack(pady=5)

start_btn = tk.Button(
    root,
    text="Start Monitoring",
    command=start_monitoring
)
start_btn.pack(pady=5)

stop_btn = tk.Button(
    root,
    text="Stop Monitoring",
    command=stop_monitoring
)
stop_btn.pack(pady=5)

status_label = tk.Label(
    root,
    text="Status: Waiting...",
    justify="left",
    anchor="w"
)
status_label.pack(pady=10)

count_label = tk.Label(
    root,
    text="Ping Count: 0"
)
count_label.pack(pady=5)

root.mainloop()