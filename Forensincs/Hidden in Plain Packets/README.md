# Hidden in Plain Packets

## Overview

* **Points:** 90
* **Category:** Forensics
* **Difficulty:** Intermediate
* **Flag:** `CyberSec_PAF{3xp10r3_th3_Unkn0wn_94627154}`

## Description

Our network monitors picked up some unusual traffic. It looks like someone was transferring internal files using an old, unencrypted protocol. We managed to capture the session, but the flag isn't in the raw text. Can you find where they hid it?

**Files included:**

* `challenge.pcapng` (The network capture)

---

## Hints

1. If the protocol doesn't support encryption, how else can you hide data in plain sight?
2. Not all "instructions" are meant to be read immediately; some might be shifted.

---

## Approach & Detailed Solution

### 1. Network Analysis

Open `challenge.pcapng` in **Wireshark**. You will notice a high volume of **TFTP (Trivial File Transfer Protocol)** packets. Since TFTP does not encrypt traffic, we can extract the objects directly.

* Go to **File > Export Objects > TFTP**.
* Click **Save All**.

**Extracted Files:**

* `instructions.txt`
* `plan`
* `program.deb` (Debian package)
* `picture1.bmp`, `picture2.bmp`, `picture3.bmp`

### 2. Decoding the Trail

The file `instructions.txt` contains a string that looks like gibberish:
`GSGCQBRFAGRAPELCGBHEGENSSVPFBJRZHFGQVFTHVFRBHESYNTGENAFSRE...`

Applying a **ROT13** cipher reveals:

> TFTP DOESNT ENCRYPT OUR TRAFFIC SO WE MUST DISGUISE OUR FLAG TRANSFER. FIGURE OUT A WAY TO HIDE THE FLAG AND I WILL CHECK BACK FOR THE PLAN

Next, decode `plan` using the same **ROT13** method:

> I USED THE PROGRAM AND HID IT WITH-DUEDILIGENCE. CHECK OUT THE PHOTOS

### 3. Identifying the Tool

The `program.deb` file is a metadata-heavy package. If you inspect it or research the challenge context, you’ll find it installs **Steghide**, a popular tool for hiding data inside images using steganography.

### 4. Extracting the Hidden Flag

From the decoded `plan`, we have two vital pieces of information:

1. **The Password:** `DUEDILIGENCE`
2. **The Target:** One of the photos.

Using a terminal, run the following command on the extracted images:

```bash
steghide extract -sf picture3.bmp -p DUEDILIGENCE

```

### 5. Final Result

The command extracts a file named `flag.txt`. Opening it reveals the flag:
**`CyberSec_PAF{3xp10r3_th3_Unkn0wn_94627154}`**

---

## Difficulty Justification: Intermediate

This challenge is rated **Intermediate** because:

* **Protocol Knowledge:** Requires understanding how to extract data from network streams (PCAP analysis).
* **Chained Logic:** The user cannot solve the final step without first identifying the cipher (ROT13), finding the hidden password, and identifying the correct third-party tool (Steghide) from the provided `.deb` file.
* **Tooling:** Requires comfort with both GUI tools (Wireshark) and command-line forensics tools.