# Loyiha: FastAPI Fayllar Katalogi va Xavfsiz Yuklash Servisi
# Muallif: Shamuratov Jahongir Javlon o‘g‘li (1004-guruh, 10-sinf)

import os, hashlib
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from app.config import APP_NAME, DATA_DIR

app = FastAPI(title=APP_NAME, version="2.0.0")
UPLOAD_DIR = DATA_DIR / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
ALLOWED = {".pdf", ".png", ".jpg", ".jpeg", ".zip", ".py", ".txt"}
MAX_SIZE = 10 * 1024 * 1024

@app.post("/api/files/upload")
async def upload_file(file: UploadFile = File(...)):
    name = os.path.basename(file.filename or "upload.bin")
    ext = Path(name).suffix.lower()
    if ext not in ALLOWED:
        raise HTTPException(status_code=400, detail=f"Ruxsat etilmagan format: {ext}")
    data = await file.read()
    if len(data) > MAX_SIZE:
        raise HTTPException(status_code=400, detail="Fayl 10 MB dan katta")
    sha = hashlib.sha256(data).hexdigest()[:16]
    dest = UPLOAD_DIR / f"{sha}_{name}"
    dest.write_bytes(data)
    return {"saved_as": dest.name, "size_bytes": len(data), "sha256": sha, "download": f"/api/files/{dest.name}"}

@app.get("/api/files")
def list_files():
    return [{"name": p.name, "size_bytes": p.stat().st_size} for p in sorted(UPLOAD_DIR.iterdir()) if p.is_file()]

@app.get("/api/files/{filename}")
def download_file(filename: str):
    p = UPLOAD_DIR / os.path.basename(filename)
    if not p.exists():
        raise HTTPException(status_code=404, detail="Fayl topilmadi")
    return FileResponse(p, filename=p.name)
