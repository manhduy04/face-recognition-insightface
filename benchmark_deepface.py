from deepface import DeepFace
import time

print("===== DEEPFACE BENCHMARK (ĐÃ CHUẨN HÓA) =====")

# Sử dụng 'retinaface' để độ chính xác cao tương đương InsightFace
# Lần đầu chạy sẽ hơi lâu một chút vì DeepFace phải tải weights của RetinaFace về máy.
DETECTOR = "retinaface" 
MODEL = "ArcFace"

# ==========================================
# 1. BENCHMARK QUÁ TRÌNH ĐĂNG KÝ (REPRESENT)
# ==========================================
start = time.time()

try:
    embedding_objs = DeepFace.represent(
        img_path="images/register/duy.jpg",
        model_name=MODEL,
        enforce_detection=False,
        detector_backend=DETECTOR
    )
    register_time = time.time() - start
    print(f"⏱️ Register (Extract Embedding): {register_time:.4f}s")
except Exception as e:
    print(f"❌ Register lỗi: {e}")


# ==========================================
# 2. BENCHMARK QUÁ TRÌNH CHECKIN (VERIFY)
# ==========================================
start = time.time()

try:
    result = DeepFace.verify(
        img1_path="images/register/duy.jpg",
        img2_path="images/register/checkin/test1.jpg",
        model_name=MODEL,
        enforce_detection=False,
        detector_backend=DETECTOR
    )
    checkin_time = time.time() - start
    print(f"⏱️ Verify (Checkin): {checkin_time:.4f}s")
    
    print("\n📊 KẾT QUẢ SO KHỚP:")
    print(f"  - Giống nhau?: {result['verified']}")
    print(f"  - Khoảng cách (Distance): {result['distance']:.4f}")
    print(f"  - Ngưỡng (Threshold): {result['threshold']}")
    
except Exception as e:
    print(f"❌ Verify lỗi: {e}")