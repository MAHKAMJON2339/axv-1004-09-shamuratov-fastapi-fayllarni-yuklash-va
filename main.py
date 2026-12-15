# Loyiha: FastAPI Fayllarni Yuklash va Yuklab Olish Servisi
# Muallif: Shamuratov Jahongir Javlon o‘g‘li (1004-guruh, 10-sinf)

import os
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse

app = FastAPI(title="FastAPI Fayl Boshqaruv Servisi")
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)
MAX_BYTES = 5 * 1024 * 1024

@app.post("/files/upload")
async def upload_file(file: UploadFile = File(...)):
    content = await file.read()
    if len(content) > MAX_BYTES:
        raise HTTPException(status_code=400, detail="Fayl 5 MB dan katta!")
    safe_name = os.path.basename(file.filename or "file.bin")
    dest = UPLOAD_DIR / safe_name
    dest.write_bytes(content)
    return {"filename": safe_name, "size_bytes": len(content), "download_url": f"/files/{safe_name}"}

@app.get("/files")
def list_files():
    return [{"filename": p.name, "size_bytes": p.stat().st_size} for p in UPLOAD_DIR.iterdir() if p.is_file()]

@app.get("/files/{filename}")
def download_file(filename: str):
    path = UPLOAD_DIR / os.path.basename(filename)
    if not path.exists():
        raise HTTPException(status_code=404, detail="Fayl topilmadi")
    return FileResponse(path, filename=path.name)
