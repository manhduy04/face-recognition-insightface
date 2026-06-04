from core.register import register_face
from core.checkin import checkin_face

if __name__ == "__main__":

    register_face(
        "images/register/duy.jpg",
        "Duy"
    )

    result = checkin_face(
        "images/register/checkin/test1.jpg"
    )

    print(result)