from fastapi import FastAPI

from .config import settings

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG
)


@app.get("/")
def root():
    return {"message": "Bonjour de Manal - version 2"}


@app.get("/health")
def health():
    return {"ok": True}
# Test du déclenchement du workflow GitHub Actions


@app.get("/medicine")
def medicine():
    return {
        "medicines": [
            {"id": 1, "name": "Paracetamol"},
            {"id": 2, "name": "Ibuprofen"},
            {"id": 3, "name": "Amoxicillin"},
        ]
    }