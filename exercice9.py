import secrets
import string

def generate_password(length):
    chars = string.ascii_lowercase + string.ascii_uppercase + string.digits
    password = ''.join(secrets.choice(chars) for i in range(length))
    return password


password = generate_password(10)
print("Password:", password)
