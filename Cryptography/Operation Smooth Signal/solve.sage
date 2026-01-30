from Crypto.Util.number import long_to_bytes

# --- MAPPING THE OBFUSCATED NAMES ---
# SECURE_CHANNEL_ID is the Modulus (p)
p = <PASTE_SECURE_CHANNEL_ID_HERE>

# BASE_FREQUENCY is the Generator (g)
g = 2 

# SESSION_TOKEN is the Public Key (A)
A = <PASTE_SESSION_TOKEN_HERE>

print("[*] Analyzing SECURE_CHANNEL_ID...")
# SageMath automatically checks factorization of (p-1)
# Since we generated it to be smooth, this function uses Pohlig-Hellman
print("[*] Solving Discrete Logarithm (this might take 20s)...")

R = Integers(p)
target = R(A)
base = R(g)

# Solve g^x = A (mod p)
x = discrete_log(target, base)

print(f"[+] Secret Exponent Recovered: {x}")
try:
    print(f"[+] Flag: {long_to_bytes(x).decode()}")
except:
    print(f"[+] Flag (Hex): {hex(x)}")