import json
import time
from urllib.request import urlopen

URL = "http://127.0.0.1:8000/files"
API = "StorageWatch API"


def get_status():
    try:
        with urlopen(URL, timeout=5) as response:
            return{API: "OK", **json.load(response)}
    except OSError:
        return {API: "DOWN"}
    
def find_alerts(before, now):
    alerts = []
    for name, status in now.items():
        if status == before.get(name, "OK"):
            continue 
        if status == "OK":
            alerts.append(f"RECOVERED {name}")
        else:
            alerts.append(f"ALERT {name} is {status}")
    return alerts
    

def main():
    print("Watching StorageWatch. Press Ctrl + C to stop.")
    before = {}
    while True:
        now = get_status()
        for alert in find_alerts(before, now):
            line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {alert}"
            print(line, flush=True)
            with open("alerts.log", "a") as log:
                log.write(line + "\n")
        before.update(now)
        time.sleep(5)
        

if __name__ == "__main__":
    main()