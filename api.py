from fastapi import FastAPI, HTTPException, UploadFile
from fastapi.responses import FileResponse

import storage

app = FastAPI(title="StorageWatch")

@app.post("/files", status_code=201)
def upload(file: UploadFile):
    name = storage.save(file.filename, file.file.read())
    return{"stored": name}

@app.get("/files")
def list_files():
    return storage.scan()


@app.get("/files/{name}")
def download(name: str):
    status = storage.scan().get(name)
    if status is None:
        raise HTTPException(404, "No file with that name")
    if status != "OK":
        raise HTTPException(500, f"File is {status}")
    return FileResponse(storage.DATA / name, filename=name)