# StorageWatch

A small file storage tool in Python that detects damaged or missing files.

## How it works

When a file is stored, StorageWatch saves its SHA-256 fingerprint.
Each check recalculates the fingerprint and compares the two.

## Usage

```
python3 storage.py put hello.txt
python3 storage.py check
```

Each file is reported as OK, DAMAGED, or MISSING.

## Next steps

- Automated tests
- Web API
- Docker and Kubernetes
- Monitoring and alerts