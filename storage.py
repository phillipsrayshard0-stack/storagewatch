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

def put(source):
    DATA.mkdir(exist_ok=True)
    name = Path(source).name
    shutil.copy(source, DATA / name)
    index = load_index()
    index[name] = fingerprint(DATA / name)
    INDEX.write_text(json.dumps(index, indent=2))
    print(f"Stored {name}")
    

def check():
    for name, expected in load_index().items():
        path = DATA / name
        if not path.exists():
            print(f"MISSING {name}")
        elif fingerprint(path) != expected:
            print(f"DAMAGED {name}")
        else:
            print(f"OK {name}")



if __name__ == "__main__":
    
    if len(sys.argv) == 3 and sys.argv[1] == "put":
     put(sys.argv[2])
    elif len(sys.argv) == 2 and sys.argv[1] == "check":
     check()
    else:
        print("Usage: python storage.py put <file> or python storage.py check")