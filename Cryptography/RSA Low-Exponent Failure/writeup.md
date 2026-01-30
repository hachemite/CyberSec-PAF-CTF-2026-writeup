

# Writeup: RSA Low-Exponent Failure

**Category:** Cryptography
**Difficulty:** Easy / Introductory

## 1. Challenge Description

Despite its massive modulus, this RSA system completely fails due to unpadded low‑exponent encryption. Leverage this flaw to retrieve the hidden plaintext.
**Given Parameters:**

* **Modulus ():** `29331922...` (A very large integer)
* **Exponent ():** `3`
* **Ciphertext ():** `89641909...`

## 2. Vulnerability Analysis

RSA encryption is defined by the congruence:


Normally, a secure RSA implementation uses padding (like PKCS#1 v1.5 or OAEP) to ensure the message  represents a very large integer. This ensures that  is significantly larger than , causing the result to wrap around the modulus many times. This "wrapping" is what secures the message.

However, in this challenge, two weaknesses align:

1. **Low Exponent:**  is the smallest possible usable public exponent.
2. **No Padding / Short Message:** The message is short enough that when treated as a number, it is relatively small.

Because of these factors, the calculation  does not exceed .


Since the result never wraps around the modulus, the "modulo " operation effectively does nothing. The ciphertext is simply the cube of the message:


## 3. Exploitation Strategy

Since , we can recover the plaintext message  simply by calculating the integer cube root of the ciphertext. We do not need to factor  or perform any complex attacks.

Once we have the integer , we convert it from a number back into ASCII bytes to read the flag.

## 4. Solutions

### Method A: Python Script

The following Python script implements the attack. It uses a binary search algorithm to find the exact integer cube root (avoiding floating-point precision errors with large numbers).

```python
from Crypto.Util.number import long_to_bytes

# --- Challenge Data ---
e = 3
c = 896419096083118202431773736028798343335743817597768753200819317377029526396679683929648389967155232096785245807034133760497354736201762422862276779018760320583976421019262114808924146626817871767376657704876053448150799605130491471671653

# --- The Attack ---
# Since m^3 < N, we just need the integer cube root of c.

def integer_root(n, root):
    """
    Finds the integer component of the n-th root of a number.
    Using binary search for precision with massive integers.
    """
    low = 0
    high = n
    while low < high:
        mid = (low + high + 1) // 2
        if mid ** root <= n:
            low = mid
        else:
            high = mid - 1
    return low

# 1. Calculate m
m_int = integer_root(c, e)

# 2. Convert integer to text
try:
    flag = long_to_bytes(m_int).decode('utf-8')
    print(f"[+] Flag Found: {flag}")
except Exception as err:
    print(f"[-] Error decoding flag: {err}")

```

### Method B: No-Code (Web Tools)

1. **WolframAlpha:** Calculate the cube root of the ciphertext.
* Query: `cube root of 89641909...`
* Result (): `44586940026848261343745260195931327177583769999602497883210343360252814868472813`


2. **CyberChef:** Convert the resulting number to text.
* Recipe: `From Decimal` -> `To Hex` -> `From Hex`


### Method C: No-Code (Web Tools)
If you prefer a single site that does everything (Math + Decoding), you can use dCode RSA Cipher.

Go to the dCode RSA tool.

Paste the Modulus (N), Exponent (e=3), and Ciphertext (C) in their respective boxes.

Click Decrypt.

dCode is smart enough to detect the "Cube Root" vulnerability and will often print the ASCII flag directly in the results sidebar on the left.


## 5. Result

Both methods yield the same flag:

**Flag:** `CyberSec_PAF{m1n1_rsa_cub3_r00t_r3v34l}`

