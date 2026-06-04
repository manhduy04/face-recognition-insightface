import cv2
import os
import time
from core.register import register_face
from core.checkin import checkin_face

def main():
    # Đường dẫn tới ảnh đăng ký gốc của bạn
    # Bạn kiểm tra xem tên file ảnh trong máy có đúng là duy.jpg không nhé
    ANH_DANG_KY_GOC = "images/register/duy.jpg" 
    TEN_CUA_BAN = "Duy"

    print("==================================================")
    print("🚀 BƯỚC 1: ĐANG NẠP ẢNH GỐC VÀO VECTOR DATABASE...")
    print("==================================================")
    
    if not os.path.exists(ANH_DANG_KY_GOC):
        print(f"❌ Lỗi: Không tìm thấy ảnh gốc tại đường dẫn: {ANH_DANG_KY_GOC}")
        print("👉 Hãy chắc chắn bạn đã để ảnh của mình vào đúng thư mục images/register/ nhé!")
        return

    try:
        # Gọi hàm đăng ký khuôn mặt từ file core/register.py của bạn
        reg_result = register_face(ANH_DANG_KY_GOC, TEN_CUA_BAN)
        print(f"✅ Đăng ký thành công tài khoản: {reg_result['name']}")
        print(f"📁 Ảnh khuôn mặt cắt ra (crop) lưu tại: {reg_result['crop_face']}")
        print(f"⏱️ Thời gian trích xuất vector: {reg_result['processing_time']}s")
    except Exception as e:
        print(f"❌ Đăng ký thất bại: {e}")
        return

    print("\n" + "="*50)
    print("🎥 BƯỚC 2: KHỞI ĐỘNG CAMERA ĐỂ TEST REAL-TIME")
    print("  - Nhìn thẳng vào camera")
    print("  - Nhấn phím [SPACE] (Dấu cách) trên bàn phím để CHECK-IN")
    print("  - Nhấn phím [Q] để TẮT CAMERA")
    print("="*50 + "\n")

    # Mở webcam
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("❌ Lỗi: Không thể mở được Webcam của máy tính!")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Lỗi: Mất tín hiệu hình ảnh từ camera")
            break

        # Copy frame để viết chữ hướng dẫn lên màn hình
        display_frame = frame.copy()
        cv2.putText(display_frame, "An [SPACE] de Checkin | [Q] de Thoat", (20, 30), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

        # Hiển thị camera lên màn hình
        cv2.imshow("Kiem tra Check-in voi InsightFace", display_frame)

        # Chờ bắt phím bấm từ bàn phím (delay 1ms)
        key = cv2.waitKey(1) & 0xFF

        # Nếu người dùng bấm phím SPACE (Dấu cách)
        if key == ord(' '):
            print("📸 Đang chụp khoảnh khắc và nhận diện...")
            try:
                # Truyền trực tiếp frame ảnh từ camera vào hàm checkin_face
                result = checkin_face(frame)
                
                print("\n" + "-"*40)
                print(f"👤 Kết quả nhận diện: {result['name']}")
                print(f"🎯 Điểm số tương đồng: {result['score']:.4f}")
                print(f"⏱️ Thời gian xử lý: {result['processing_time']}s")
                print("-"*40)
            except Exception as e:
                print(f"❌ Lỗi khi quét mặt: {e}")

        # Nếu người dùng bấm phím Q -> Thoát chương trình
        elif key == ord('q'):
            print("👋 Đang đóng camera...")
            break

    # Giải phóng tài nguyên camera và đóng cửa sổ hiển thị
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()