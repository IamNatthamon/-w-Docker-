CREATE TABLE detections (
    id SERIAL PRIMARY KEY,
    label VARCHAR(50) NOT NULL,
    confidence FLOAT NOT NULL,
    image_path TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
