import faiss
import cv2
import numpy as np
import time
import os
import json
from datetime import datetime

from core.model import face_app
from core.database import (
    load_index,
    save_index,
    load_metadata,
    save_metadata
)

FACE_FOLDER = "database/faces"
LOG_FILE = "logs/register.log"

os.makedirs(FACE_FOLDER, exist_ok=True)
os.makedirs("logs", exist_ok=True)

def register_face(image_path, person_name):
    start_time = time.time()
    image = cv2.imread(image_path)

    if image is None:
        raise Exception("Không đọc được ảnh")

    faces = face_app.get(image)
    if len(faces) == 0:
        raise Exception("Không tìm thấy khuôn mặt")

    # Lấy khuôn mặt đầu tiên
    face = faces[0]

    # =====================
    # Crop khuôn mặt (ĐÃ SỬA LỖI TỌA ĐỘ ÂM)
    # =====================
    x1, y1, x2, y2 = face.bbox.astype(int)
    
    # Đảm bảo tọa độ không vượt khỏi biên của ảnh
    h, w, _ = image.shape
    x1, y1 = max(0, x1), max(0, y1)
    x2, y2 = min(w, x2), min(h, y2)

    crop_face = image[y1:y2, x1:x2]
    crop_path = os.path.join(FACE_FOLDER, f"{person_name}.jpg")
    cv2.imwrite(crop_path, crop_face)

    # =====================
    # Embedding & Normalize
    # =====================
    embedding = face.embedding.astype(np.float32).reshape(1, -1)
    faiss.normalize_L2(embedding)

    # =====================
    # FAISS Index
    # =====================
    index = load_index()
    current_id = index.ntotal
    index.add(embedding)
    save_index(index)

    # =====================
    # Metadata
    # =====================
    metadata = load_metadata()
    metadata[str(current_id)] = {
        "name": person_name,
        "image_path": image_path,
        "crop_face": crop_path
    }
    save_metadata(metadata)

    elapsed = round(time.time() - start_time, 4)

    # =====================
    # Log ghi nhận
    # =====================
    log_data = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "action": "register",
        "id": current_id,
        "name": person_name,
        "processing_time": elapsed
    }

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(log_data, ensure_ascii=False) + "\n")

    print(f"[REGISTER] {person_name} - {elapsed}s")
    return {
        "id": current_id,
        "name": person_name,
        "crop_face": crop_path,
        "processing_time": elapsed
    }