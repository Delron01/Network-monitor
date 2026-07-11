import subprocess
import platform
import time
from datetime import datetime

# List of hosts to monitor
HOSTS = [
    "8.8.8.8",
    "1.1.1.1",
    "google.com"
]

# Time between checks (seconds)
CHECK_INTERVAL = 10


def ping(host):
    """Return True if the host responds to a ping."""
    system = platform.system().lower()

    if system == "windows":
        command = ["ping", "-n", "1", host]
    else:
        command = ["ping", "-c", "1", host]

    result = subprocess.run(
        command,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    return result.returncode == 0


def monitor():
    print("Starting network monitor...")
    print("-" * 40)

    while True:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        for host in HOSTS:
            status = "UP" if ping(host) else "DOWN"
            print(f"[{timestamp}] {host}: {status}")

        print("-" * 40)
        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    try:
        monitor()
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")