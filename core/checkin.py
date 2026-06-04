import faiss
import cv2
import numpy as np
import time
import os
import json
from datetime import datetime

from core.model import face_app
from core.database import load_index, load_metadata

# Ngưỡng Cosine Similarity (Càng gần 1 càng giống, > 0.45 thường là cùng 1 người)
THRESHOLD = 0.45 

CHECKIN_FOLDER = "images/checkin_log"
LOG_FILE = "logs/checkin.log"

os.makedirs(CHECKIN_FOLDER, exist_ok=True)
os.makedirs("logs", exist_ok=True)

def checkin_face(image_input): # Đổi tham số từ image_path thành image_input
    start_time = time.time()
    
    # =======================================================
    # SỬA ĐỔI: Tự động nhận diện kiểu dữ liệu đầu vào (Path hoặc Frame)
    # =======================================================
    if isinstance(image_input, str):
        image = cv2.imread(image_input)
    else:
        image = image_input  # Nếu là numpy array từ camera thì dùng luôn

    if image is None:
        raise Exception("Không đọc được dữ liệu ảnh")

    # =====================
    # Lưu ảnh lịch sử checkin
    # =====================
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    saved_checkin = os.path.join(CHECKIN_FOLDER, f"{timestamp}.jpg")
    cv2.imwrite(saved_checkin, image)

    # =====================
    # Nhận diện khuôn mặt bằng InsightFace
    # =====================
    faces = face_app.get(image)
    if len(faces) == 0:
        raise Exception("Không tìm thấy khuôn mặt")

    face = faces[0]

    # =====================
    # Trích xuất & Chuẩn hóa Vector
    # =====================
    embedding = face.embedding.astype(np.float32).reshape(1, -1)
    faiss.normalize_L2(embedding)

    # =====================
    # Tìm kiếm trong FAISS
    # =====================
    index = load_index()
    metadata = load_metadata()

    if index.ntotal == 0:
        return {"name": "Unknown (DB Empty)", "score": 0.0, "processing_time": 0.0}

    D, I = index.search(embedding, 1)
    score = float(D[0][0])
    idx = int(I[0][0])

    elapsed = round(time.time() - start_time, 4)

    # =====================
    # Kiểm tra kết quả khớp dựa trên Threshold
    # =====================
    if score >= THRESHOLD: 
        person = metadata.get(str(idx), {})
        result = {
            "name": person.get("name", "Unknown"),
            "score": score,
            "processing_time": elapsed
        }
    else: 
        result = {
            "name": "Unknown",
            "score": score,
            "processing_time": elapsed
        }

    # =====================
    # Ghi log checkin
    # =====================
    log_data = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "action": "checkin",
        "name": result["name"],
        "score": result["score"],
        "processing_time": result["processing_time"],
        "image": saved_checkin
    }

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(log_data, ensure_ascii=False) + "\n")

    return result