from app.auth.security import hash_password, verify_password, create_access_token

password = "Mustapha123"

hashed = hash_password(password)

print("Hashed Password:")
print(hashed)

print()

print("Verification:")
print(verify_password(password, hashed))

print()

print("JWT Token:")
print(create_access_token({"sub": "mustyabu592@gmail.com"}))