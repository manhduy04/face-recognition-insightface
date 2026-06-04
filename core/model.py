import os
from insightface.app import FaceAnalysis

# Khởi tạo FaceAnalysis
face_app = FaceAnalysis(
    name="buffalo_l",
    providers=["CPUExecutionProvider"] # Chạy trên CPU
)

# SỬA: ctx_id=-1 để chạy trên CPU đồng bộ với provider ở trên
face_app.prepare(
    ctx_id=-1, 
    det_size=(640, 640)
)