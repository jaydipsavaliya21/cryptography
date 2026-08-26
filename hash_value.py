import hashlib
message =  input("Enter text :")

h = hashlib.md5(message.encode()).hexdigest()

print("MD5 Hash :", h)
