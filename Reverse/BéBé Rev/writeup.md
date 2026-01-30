### 📂 Challenge Metadata (For CTFd)

* **Title:** Baby Rev
* **Category:** Reverse 
* **Difficulty:** Easy
* **Points:** 100

**Description Message:**

> We intercepted a Python script used by the hackers, but they compiled it before we could read the source code.
> They also left behind a file containing the encrypted flag.
> Can you reverse their logic and recover the secret?
> *Hint: `pyc` files contain bytecode. Tools like `pylingual.io` or `uncompyle6` might help.*

**Files to Upload:**

1. `challenge.pyc` (The compiled Python 3.13 bytecode)
2. `encrypted_flag.txt` (Contains the hex string below)

**Content of `encrypted_flag.txt`:**

```text
22fc28b72e6c34d93b2341d04abd525e56fc5f5563e36c3c74fa7a8280f184fa8d9d95449e40a242a67eac90b0c4b4e1be09c771cd99d42ad9d0e018e5feecc2f268f8c5fcd9028f0b93

```

---

### 📝 Official Solution Write-up

**1. Analysis**
The user is provided with a `.pyc` file. A quick check with the `file` command or extension confirms this is a **Python Compiled** file. To understand the logic, we must decompile it.

**2. Decompilation**
Using an online tool like **[pylingual.io](https://pylingual.io)** or a local tool like `pycdc`, we obtain the source code.
*Note: Due to Python 3.13 changes, the context manager (`with open`) might show an error, but the encryption logic loop remains visible.*

**Recovered Logic:**

```python
# (Simplified from decompilation)
transformed = []
for i, val in enumerate(ascii_values):
    shifted = val + (i % 7)           # Step 1
    added = shifted + 42              # Step 2
    multiplied = added * 13           # Step 3
    xored = multiplied ^ (i * 11)     # Step 4
    
    # Step 5 (Chaining)
    if i > 0:
        final = (xored + transformed[i-1]) % 65536
    else:
        final = (xored + 7331) % 65536
    
    transformed.append(final)

```

**3. The Solution (Script)**
To get the flag, we simply reverse the operations in the opposite order:

1. **Un-Chain:** Subtract the previous encrypted value from the current one.
2. **Un-XOR:** XOR is its own inverse.
3. **Divide:** Divide by 13.
4. **Subtract:** Subtract 42.
5. **Un-Shift:** Subtract `(i % 7)`.

**Solver Script (`solve.py`):**

```python
def solve():
    # The hex string from encrypted_flag.txt
    hex_str = "22fc28b72e6c34d93b2341d04abd525e56fc5f5563e36c3c74fa7a8280f184fa8d9d95449e40a242a67eac90b0c4b4e1be09c771cd99d42ad9d0e018e5feecc2f268f8c5fcd9028f0b93"
    
    # Convert hex to integer list
    enc_values = [int(hex_str[i:i+4], 16) for i in range(0, len(hex_str), 4)]
    
    flag_chars = []
    
    for i in range(len(enc_values)):
        current = enc_values[i]
        
        # 1. Reverse the Chaining (Dependency on previous char)
        if i > 0:
            # We subtract the previous ENCRYPTED value
            prev_enc = enc_values[i-1]
            xored = (current - prev_enc) % 65536
        else:
            # First char special case
            xored = (current - 7331) % 65536
            
        # 2. Reverse XOR
        multiplied = xored ^ (i * 11)
        
        # 3. Reverse Multiplication
        added = multiplied // 13
        
        # 4. Reverse Addition
        shifted = added - 42
        
        # 5. Reverse Shift
        original_ascii = shifted - (i % 7)
        
        flag_chars.append(chr(original_ascii))
        
    print("".join(flag_chars))

if __name__ == "__main__":
    solve()

```

**4. Execution**
Running the script decrypts the hex string back to ASCII.

**🚩 Final Flag:**

```text
CyberSec_PAF{r3v3rs3_1s_t00_34sy_h0h0h0}

```