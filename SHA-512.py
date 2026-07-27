import hashlib

text=input("enter a string to generate hash:")
sha512_result=hashlib.sha512(text.encode())
print("\n--- SHA-512 HASH---")
print("SHA-1 (HEX):",sha512_result.hexdigest())
print("SHA-1 output size(in bites):",len(sha512_result.digest())*8)
