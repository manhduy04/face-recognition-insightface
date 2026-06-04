from core.register import register_face
from core.checkin import checkin_face

print("===== REGISTER =====")

register_face(
    "images/register/duy.jpg",
    "Duy"
)

print("===== CHECKIN =====")

result = checkin_face(
    "images/register/checkin/test1.jpg"
)

print(result)