import random
import string


def code_generator():
    letters = string.ascii_letters + string.digits
    return "".join(random.choice(letters) for _ in range(5))