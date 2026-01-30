

# 📝 Official Writeup: Operation Smooth Signal

**Category:** Cryptography
**Difficulty:** Hard
**Author:** SecOps Club & Pak-Austria Fachhochschule
**Points:** 500 (Dynamic)

### Description:

We intercepted a strange transmission between two rogue servers. They seem to be establishing a secure key exchange using a custom protocol called "MIL-STD-1024".

Our cryptanalysts believe the SECURE_CHANNEL_ID parameter looks suspicious. It behaves like a prime number, but is it a good prime number?

Recover the Secret Exponent used to generate the Session Token. That exponent is the flag.

Download:

[Link to intercepted_signal.txt]

Hint (Unlock after 2 hours):

"Don't let the variable names fool you. This looks a lot like Diffie-Hellman. Check the factors of (SECURE_CHANNEL_ID - 1)."

## 1. Challenge Description & Analysis

The challenge provides a file named `intercepted_signal.txt` containing three variables with military-style names:

```text
# INTERCEPTED ENCRYPTED TRANSMISSION
# PROTOCOL: MIL-STD-1024-SECURE

SECURE_CHANNEL_ID = 143... (1024-bit number)
BASE_FREQUENCY    = 2
SESSION_TOKEN     = 849... (1024-bit number)

```

### 🕵️ Step 1: De-obfuscation (Reconnaissance)

The first step is realizing that "MIL-STD-1024" is not a real protocol. We must map these variables to standard Cryptography concepts.

* `SECURE_CHANNEL_ID` is a large number. In crypto, this is usually the **Modulus ()**.
* `BASE_FREQUENCY` is `2`. In Diffie-Hellman, the generator is often a small number like 2 or 5. This is the **Generator ()**.
* `SESSION_TOKEN` is the result of the exchange. This corresponds to the **Public Key ()**.

**Conclusion:** We are facing a **Discrete Logarithm Problem (DLP)**.
We have . We need to find  (the secret exponent/flag).

---

## 2. Mathematical Theory (The "Why")

### The Discrete Logarithm Problem (DLP)

The security of Diffie-Hellman relies on the assumption that solving  for  is computationally impossible when  is a large, safe prime (e.g., 2048 bits).

However, this security depends entirely on the mathematical structure of the number .

### The Vulnerability: "Smooth" Primes

A number is called **-smooth** if all its prime factors are less than or equal to .
In this challenge, the administrator generated  by multiplying many small 16-bit primes together:

Because  factors into many small numbers, the group  has many small subgroups. This allows us to use the **Pohlig-Hellman Algorithm**.

### The Pohlig-Hellman Attack

Instead of solving the hard problem , we solve many **tiny** problems.

1. **Decomposition:** We factor the group order  into small primes: .
2. **Solving Subgroups:** For each small factor , we calculate . This reduces the search space from size  () to size  (). A computer can solve  instantly.
3. **Reconstruction (CRT):** Once we have , we use the **Chinese Remainder Theorem (CRT)** to stitch them back together into the full secret .

**Mathematical Summary:**


---

## 3. The Solution (How to Exploit)

Standard Python is too slow to implement Pohlig-Hellman manually during a CTF. The professional way to solve this is using **SageMath**, a powerful mathematics software that includes this attack by default.

### The Solver Script (`solve.sage`)

```python
# Save this file as solve.sage
from Crypto.Util.number import long_to_bytes

# --- 1. PASTE DATA FROM intercepted_signal.txt ---
# Map the weird names to standard Diffie-Hellman variables
p = <PASTE_SECURE_CHANNEL_ID_HERE>
g = 2
A = <PASTE_SESSION_TOKEN_HERE>

print("[*] Target Parameters Loaded.")
print(f"[*] Modulus P bit-length: {p.nbits()}")

# --- 2. THE ATTACK ---
print("[*] Analyzing group order (p-1)...")

# SageMath setup
R = Integers(p)
target = R(A)
base = R(g)

# The 'discrete_log' function in SageMath is smart.
# It automatically factors (p-1). If it sees small factors,
# it automatically applies the Pohlig-Hellman attack.
print("[*] Running Discrete Logarithm solver (Pohlig-Hellman)...")
x = discrete_log(target, base)

# --- 3. RECOVER FLAG ---
print(f"[+] Secret Exponent (x) Found: {x}")

try:
    flag = long_to_bytes(x).decode()
    print(f"\n[SUCCESS] FLAG: {flag}")
except:
    print(f"\n[ERROR] Could not decode flag. Raw integer: {x}")

```

### Steps to Run:

1. Install SageMath (`sudo apt install sagemath` on Linux).
2. Copy the numbers from the challenge file into the script.
3. Run in terminal: `sage solve.sage`.

---

## 4. How to use this explanation?

### For Students (During the CTF)

* **Do not give them this document.**
* If they are stuck, give them **Conceptual Hints**:
* *Hint 1:* "Have you checked if the Channel ID is a prime number? What about Channel ID minus 1?"
* *Hint 2:* "The variables map to ."



### For the "Chef Technique" (Debriefing)

After the CTF is over, use this writeup to teach the lesson:

1. **Show the Code:** Show them the `solve.sage` script.
2. **The Lesson:** "Never roll your own crypto parameters." Just because a number is big (1024 bits) doesn't mean it's secure. The **internal structure** (factors) matters.
3. **The Tool:** Introduce them to **SageMath** as the ultimate tool for Crypto CTFs.

**Flag:** `CyberSec_PAF{Sm00th_Pr1m3s_Br34k_D1ff13_H3llm4n}`