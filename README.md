# FastAPI Fayllar Katalogi va Xavfsiz Yuklash Servisi — Shamuratov Jahongir Javlon o‘g‘li

> **Al-Xorazmiy Vorislari • 10-sinf (1004-guruh) Choraklik Loyiha**

- **Muallif (O'quvchi):** Shamuratov Jahongir Javlon o‘g‘li
- **Yo'nalish:** Advanced Python Back-end va Prompt Engineering (`axvhub.uz/10-sinf-python`)
- **Mavzu:** II-bob · FastAPI — Fayllar bilan ishlash
- **Loyiha turi:** `DYNAMIC`

## Loyiha tavsifi
FastAPI UploadFile, FileResponse va SHA-256 checksum bilan fayllarni yuklash, qidirish, metadata saqlash va yuklab olish mikroservisi.

## Fayllar tuzilmasi
- `.env.example`
- `.gitignore`
- `Dockerfile`
- `app/__init__.py`
- `app/config.py`
- `app/main.py`
- `docker-compose.yml`
- `requirements.txt`
- `tests/test_app.py`

## Ishga tushirish (Lokal)
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Docker orqali ishga tushirish
```bash
docker compose up --build
```
