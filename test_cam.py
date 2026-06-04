import cv2
import time
from core.checkin import checkin_face

def main():
    # Khởi tạo camera (0 thường là webcam tích hợp của máy)
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Không thể mở được camera!")
        return

    print("\n" + "="*50)
    print("🎥 HỆ THỐNG KIỂM TRA CAMERA REAL-TIME")
    print("  - Nhìn vào cam và nhấn [SPACE] (Dấu cách) để Check-in")
    print("  - Nhấn phím [Q] để tắt camera")
    print("="*50 + "\n")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Lỗi mất tín hiệu frame từ camera")
            break

        # Sao chép frame để chèn text hiển thị, giữ frame gốc đi xử lý nhận diện
        display_frame = frame.copy()
        cv2.putText(display_frame, "An [SPACE] de Checkin | [Q] de Thoat", (15, 30), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

        # Hiển thị cửa sổ camera
        cv2.imshow("Webcam Verification - InsightFace", display_frame)

        # Đọc phím bấm
        key = cv2.waitKey(1) & 0xFF

        # Nếu bấm Space -> Thực hiện check-in
        if key == ord(' '):
            print("📸 Đang quét khuôn mặt...")
            try:
                # Truyền trực tiếp ma trận ảnh (frame) vào xử lý
                result = checkin_face(frame)
                
                print("\n" + "-"*35)
                print(f"👤 Nhân viên: {result['name']}")
                print(f"🎯 Điểm tương đồng: {result['score']:.4f}")
                print(f"⏱️ Thời gian phản hồi: {result['processing_time']}s")
                print("-"*35)
            except Exception as e:
                print(f"❌ Không check-in được: {e}")

        # Nếu bấm Q -> Thoát
        elif key == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()