# Diffie-Hellman Key Exchange

p = int(input("Enter a prime number (p): "))
g = int(input("Enter a generator (g): "))

alice_private = int(input("Enter Alice's private key: "))
bob_private = int(input("Enter Bob's private key: "))

alice_public = pow(g, alice_private, p)
bob_public = pow(g, bob_private, p)

alice_shared_key = pow(bob_public, alice_private, p)
bob_shared_key = pow(alice_public, bob_private, p)

print("\n--- Diffie-Hellman Key Exchange ---")
print("Prime Number (p):", p)
print("Generator (g):", g)

print("\nAlice")
print("Private Key:", alice_private)
print("Public Key:", alice_public)

print("\nBob")
print("Private Key:", bob_private)
print("Public Key:", bob_public)

print("\nShared Secret Key")
print("Alice's Key:", alice_shared_key)
print("Bob's Key:", bob_shared_key)

if alice_shared_key == bob_shared_key:
    print("\nKey Exchange Successful!")
else:
    print("\nKey Exchange Failed!")
