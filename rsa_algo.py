from math import gcd

# Function to find modular inverse
def mod_inverse(e, phi):
    for d in range(1, phi):
        if (d * e) % phi == 1:
            return d
    return None

# Input two prime numbers
p = int(input("Enter first prime number (p): "))
q = int(input("Enter second prime number (q): "))

# Step 1: Calculate n
n = p * q

# Step 2: Calculate Euler's Totient
phi = (p - 1) * (q - 1)

# Step 3: Choose e
e = 2
while e < phi:
    if gcd(e, phi) == 1:
        break
    e += 1

# Step 4: Calculate d
d = mod_inverse(e, phi)

print("\nPublic Key (e, n):", (e, n))
print("Private Key (d, n):", (d, n))

# Input message (must be less than n)
message = int(input("\nEnter message (number less than n): "))

# Encryption
cipher = pow(message, e, n)
print("Encrypted message:", cipher)

# Decryption
plain = pow(cipher, d, n)
print("Decrypted message:", plain)
