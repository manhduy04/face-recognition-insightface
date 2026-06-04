import time

from core.register import register_face
from core.checkin import checkin_face

print("===== INSIGHTFACE =====")

start = time.time()

register_face(
    "images/register/duy.jpg",
    "Duy"
)

register_time = time.time() - start

start = time.time()

result = checkin_face(
    "images/register/checkin/test1.jpg"
)

checkin_time = time.time() - start

print(
    f"Register: {register_time:.4f}s"
)

print(
    f"Checkin: {checkin_time:.4f}s"
)

print(result) 