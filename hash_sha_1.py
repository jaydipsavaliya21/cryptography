import hashlib

text = input("Enter a string to generate hash: ")

sha1_result = hashlib.sha1(text.encode())
print("\n--- SHA-1 Hash---")
print("SHA-1 (hex) :", sha1_result.hexdigest())
print("SHA-1 Output size (in bits): ", len(sha1_result.digest ())* 8)
