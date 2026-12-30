import hashlib
import json
import shutil
import sys
from pathlib import Path

DATA = Path("data")             # wheree stored files live
INDEX = Path("index.json")       # remembers each file's fingerprint


def fingerprint(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def load_index():
    return json.loads(INDEX.read_text()) if INDEX.exists() else {}

def save(name, content):
    name = Path(name).name
    DATA.mkdir(exist_ok=True)
    (DATA / name).write_bytes(content)
    index = load_index()
    index[name] = hashlib.sha256(content).hexdigest()
    INDEX.write_text(json.dumps(index, indent=2))
    return name

def scan():
    results = {}
    for name, expected in load_index().items():
        path = DATA / name
        if not path.exists():
            results[name] = "MISSING"
        elif fingerprint(path) != expected:
            results[name] = "DAMAGED"
        else:
            results[name] = "OK"
        return results
    
    
def put(source):
    name = save(source, Path(source).read_bytes())
    print(f"Stored {name}")
    

def check():
    for name, status in scan().items():
        print(f"{status} {name}")



if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "put":
     put(sys.argv[2])
    elif len(sys.argv) == 2 and sys.argv[1] == "check":
     check()
    else:
        print("Usage: python storage.py put <file> or python storage.py check")