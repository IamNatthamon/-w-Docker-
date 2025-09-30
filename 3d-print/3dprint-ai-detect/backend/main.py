import os, uuid
from fastapi import FastAPI, UploadFile, File
from sqlalchemy import create_engine, text
from model import model_loader

DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql://user:pass@db:5432/detectdb')
engine = create_engine(DATABASE_URL)

app = FastAPI()

UPLOAD_DIR = './uploads'
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post('/infer')
async def infer(file: UploadFile = File(...)):
    img_id = str(uuid.uuid4()) + '.jpg'
    img_path = os.path.join(UPLOAD_DIR, img_id)
    with open(img_path, 'wb') as f:
        f.write(await file.read())

    label, confidence = model_loader.predict(img_path)

    with engine.begin() as conn:
        conn.execute(
            text('INSERT INTO detections (label, confidence, image_path) VALUES (:l, :c, :p)'),
            {'l': label, 'c': confidence, 'p': img_path}
        )

    return {'label': label, 'confidence': confidence, 'image_path': img_path}

@app.get('/detections')
async def get_detections(limit: int = 6):
    with engine.begin() as conn:
        rows = conn.execute(
            text('SELECT id, label, confidence, image_path, created_at FROM detections ORDER BY created_at DESC LIMIT :lim'),
            {'lim': limit}
        ).fetchall()
    return [dict(r._mapping) for r in rows]
