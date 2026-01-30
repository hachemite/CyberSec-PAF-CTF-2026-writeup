import struct
import socket
import time

# --- 1. CONFIGURATION ---
HOST = "beast.secops-ensaf.com" # Replace with your IP
PORT = 1337

def ror(val, bits):
    """Rotate Right 32-bit integer logic."""
    return ((val >> bits) | (val << (32 - bits))) & 0xFFFFFFFF

def solve_math():
    # Target values from the binary's check_key function
    a = 0xf23a24fb
    b = 0xe8e7be94
    c = 0x501a6742
    d = 0x0478953f

    print("[*] Reversing mixing steps...")
    
    # Apply inverse operations in reverse order
    a = (a - d) & 0xFFFFFFFF           # Inverse of Step 6
    b = b ^ 0xCAFEBABE                 # Inverse of Step 5
    d = d ^ ror(c, 4)                  # Inverse of Step 4
    c = (c + b) & 0xFFFFFFFF           # Inverse of Step 3
    b = (b - a) & 0xFFFFFFFF           # Inverse of Step 2
    a = a ^ 0xDEADBEEF                 # Inverse of Step 1

    # Convert integers to 16-byte Little-Endian string
    return struct.pack('<IIII', a, b, c, d)

# --- 2. EXECUTION ---
try:
    key = solve_math()
    print(f"[+] Calculated Key: {key}")

    # Connect to the Beast
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(5)
    s.connect((HOST, PORT))

    # Read the prompt, then strike
    print(s.recv(1024).decode())
    s.sendall(key + b'\n')

    # Catch the flag
    time.sleep(0.5)
    print(f"FLAG: {s.recv(4096).decode()}")
    s.close()

except Exception as e:
    print(f"[-] Failed: {e}")