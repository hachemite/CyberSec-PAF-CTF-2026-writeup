# 📝 Official Writeup: WASM Secure Vault

**Category:** Reverse Engineering

**Difficulty:** Intermediate

**Points:** 200 (Dynamic)

**Goal:** Breach the "unhackable" WebAssembly vault and recover the hidden secret key.

---

## 1. Analysis: What is WebAssembly?

WebAssembly (WASM) is a binary instruction format for a stack-based virtual machine. It's designed as a compilation target for high-level languages like C, C++, and Rust, enabling high-performance applications on web pages.

Many developers mistakenly believe that because WASM is a **binary format**, it is immune to reverse engineering. However, WASM follows a strict module structure, and unless explicitly obfuscated, it often leaves strings and data segments in plain sight.

---

## 2. Reconnaissance (The Hunt)

When we visit the challenge URL, the application appears to be a simple password vault. To find the logic, we need to see how the browser handles the "Check" button.

1. **Open Developer Tools:** Press `F12` or `Ctrl+Shift+I`.
2. **Inspect Network Traffic:** Refresh the page and look at the **Network** tab.
3. **Identify the Binary:** You will notice a file named `vault.wasm` being fetched by the browser.
4. **Download:** Right-click `vault.wasm` and select **Save as...** or **Open in new tab** to download the binary to your machine.

---

## 3. Dissecting the Binary (WASM to WAT)

A `.wasm` file is a compiled binary. To read it, we must convert it to **WebAssembly Text format (.wat)**, which is the human-readable representation of the binary.

### Option A: The "Pro" Way (Command Line)

If you have the **WebAssembly Binary Toolkit (WABT)** installed, run:

```bash
wasm2wat vault.wasm -o vault.wat

```

### Option B: The "Fast" Way (Browser)

Use an online tool like the **[Wasm2Wat Online Demo](https://webassembly.github.io/wabt/demo/wasm2wat/)**. Simply upload the `vault.wasm` file, and the text version will appear instantly.

---

## 4. Finding the Flag

Inside the `.wat` file, we are looking for the **Data Section**. In WASM, static strings (like passwords, error messages, or flags) are stored in memory segments defined at the end of the file.

Scroll to the bottom of the decompiled code and look for a `(data ...)` entry:

```wat
(data (i32.const 32) "CyberSec_PAF{R3v3r53_15_th3_w4y_WAS_M}\00")

```

**The logic revealed:**

* `i32.const 32`: This tells the program to store the following string at memory offset **32**.
* The string itself is our flag.

### Alternative Method: The "Lazy" Way (Strings)

Since the flag is stored as a plain string inside the binary, a simple `strings` command in Linux/Mac or a regex search in Python (as shown in the `exploit.py` provided) will also work:

```bash
strings vault.wasm | grep "CyberSec_PAF"

```

---

## 5. Result

By inspecting the memory segments of the WASM module, we recovered the secret:

**Flag:** `CyberSec_PAF{R3v3r53_15_th3_w4y_WAS_M}`

---

**Next Step:** Would you like me to help you create a "mysterious" description for a **Forensics** or **OSINT** challenge next?