import hashlib
message =  input("Enter text :")

h = hashlib.sha1(message.encode()).hexdigest()

print("MD5 Hash :", h)
