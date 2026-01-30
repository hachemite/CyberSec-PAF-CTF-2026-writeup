# 📝 Official Writeup: The Beast's Lair

**Category:** Reverse Engineering / Cryptography

**Difficulty:** Hard

**Goal:** Reverse a custom mixing algorithm and bypass a network timeout to retrieve the flag.

---

## 1. Problem Analysis

The challenge presents us with a Linux binary (`beast.bin`) and a remote server. Upon initial interaction, we observe three critical obstacles:

1. **Strict Input Validation:** The key must be exactly **16 bytes**.
2. **The Anti-Debug/Timer Trap:** The program uses `ptrace` to detect debuggers and `alarm(10)` to close the connection after 10 seconds. We cannot solve this manually.
3. **Mathematical Mixing:** Our 16-byte input is treated as four 32-bit integers () and put through a series of bitwise and arithmetic transformations.

---

## 2. Reversing the Ritual (Logic Analysis)

Using a decompiler (like Ghidra or Dogbolt), we extract the logic from the `check_key` function. To recover the input, we must apply the **Inverse Operation** to each step in **Exact Reverse Order**.

### The Forward Logic (Encryption)

1. `a ^= 0xDEADBEEF`
2. `b += a`
3. `c -= b`
4. `d ^= ROR(c, 4)`
5. `b ^= 0xCAFEBABE`
6. `a += d`

### The Target Values (The Lock)

If the math is correct, the final values must be:

* **:** `0xf23a24fb`
* **:** `0xe8e7be94`
* **:** `0x501a6742`
* **:** `0x0478953f`

---

## 3. The Solution Strategy (Inverse Math)

To find the original , we work backward from the target values.

| Step | Forward Operation | **Inverse (Reverse) Operation** |
| --- | --- | --- |
| **1** | `a = a + d` | `a = a - d` |
| **2** | `b = b ^ 0xCAFEBABE` | `b = b ^ 0xCAFEBABE` (XOR is its own inverse) |
| **3** | `d = d ^ ROR(c, 4)` | `d = d ^ ROR(c, 4)` |
| **4** | `c = c - b` | `c = c + b` |
| **5** | `b = b + a` | `b = b - a` |
| **6** | `a = a ^ 0xDEADBEEF` | `a = a ^ 0xDEADBEEF` |

---

## 4. Automated Exploit Script

Since we only have 10 seconds to connect, calculate, and send the key, we use a Python script to handle the network socket and the math simultaneously.

```python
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

```

---

## 5. Result

When the script is executed, it instantly solves the arithmetic and sends the 16-byte payload before the `alarm(10)` can trigger.

**Key Found:** `S1l3ntW4lk3rK3y!`

**Flag:** `CyberSec_PAF{m3El2M_tHeB2astHAsBeeNEaTen}`

---

### 💡 Key Takeaways

1. **Endianness:** In C/C++, 32-bit integers are stored in memory in **Little-Endian** order. Python's `struct.pack('<I', ...)` is essential to maintain this order.
2. **Bitwise Symmetry:** XORing a value twice with the same key returns the original value.
3. **Speed:** In CTFs, if a challenge has a timeout, always prioritize a script over manual entry.
