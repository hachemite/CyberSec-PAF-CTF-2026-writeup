# 🕵️ Challenge Name: The Ghost in the Console

**Category:** Web / Exploitation

**Difficulty:** ⭐⭐⭐ (Intermediate)

**Author:** CyberSec_PAF

---

## 📝 Challenge Description

**The Story:** The *Global SecOps Defense* corporate portal was recently updated. A whistleblower has reported that while the front-end looks secure, the system’s "Maintenance Mode" still relies on ancient, broken authentication logic. We’ve secured a guest account for you. Your mission is to pivot from a lowly employee profile to the Administrative Console and find the **Master Config Key** hidden deep within the server’s protected storage.

Be warned: the Admin Console is equipped with a modern **Command Filter (Jail)** that detects and blocks common hacking tools. You'll need to be creative to read the sensitive files.

---

## 🛠️ Detailed Solution

### Phase 1: Authentication Bypass (IDOR)

The application uses an **Insecure Direct Object Reference (IDOR)** vulnerability. It trusts the `id` provided in the URL to determine who you are without verifying if you have the right to see that data.

1. **Access the Portal:** Navigate to the home page and click "View My Profile." You are redirected to `http://<target-ip>:5000/profile?id=1`.
2. **The Roadblock:** On your profile, there is a link to the **System Console**. Clicking it takes you to `/admin/secret_report?user_id=1`. The server responds with **403 Access Denied** because guest users (ID 1) aren't allowed in the console.
3. **The Pivot:** By analyzing the application or fuzzing the IDs, you discover that the System Administrator’s ID is `2004`.
4. **The Exploit:** Manually change the URL parameter to `user_id=2004`.
* **New URL:** `http://<target-ip>:5000/admin/secret_report?user_id=2004`


5. **Success:** The server incorrectly authorizes you as the admin, granting you access to the **System Maintenance Console**.

---

### Phase 2: Enumeration & Reconnaissance

Now that you have access to a web-based terminal, you must find where the secret key is hidden. However, the terminal is a "Restricted Shell."

1. **Exploring the File System:** You need to find where sensitive data is kept. Standard Linux directories like `/usr/local/` are prime targets.
2. **Recursive Listing:** Run a recursive list command to see every subdirectory:
* **Command:** `ls -R /usr/local/secret_storage`
* **Result:** You discover a deeply nested path: `/usr/local/secret_storage/deep_safe/v2/`.


3. **Finding Hidden Files:** Navigating to that directory with a standard `ls` shows nothing. Hackers often hide files by starting the filename with a dot (`.`).
* **Command:** `ls -la /usr/local/secret_storage/deep_safe/v2/`
* **Discovery:** A hidden file named `.config_master_key` is revealed.



---

### Phase 3: The Jailbreak (Filter Bypass)

The final challenge is reading the file. The server employs a "Jail" that monitors your input. If you type words like `cat`, `more`, `grep`, or `flag`, the command is instantly blocked.

1. **Testing the Jail:** If you try `cat /usr/local/secret_storage/deep_safe/v2/.config_master_key`, you get a "Security Alert" and the command fails.
2. **The Bypass Strategy:** In Linux, there are many ways to read a file without using the `cat` command. We need to find an alternative binary that is not on the **Blacklist**.
* **Alternative 1:** `tac` (Reads a file backwards, often overlooked by simple filters).
* **Alternative 2:** `nl` (Numbers lines but outputs the file content).
* **Alternative 3:** `base64` (Encodes the file, which you can then decode locally).


3. **Final Payload:**
```bash
tac /usr/local/secret_storage/deep_safe/v2/.config_master_key

```


4. **Result:** The server executes the command because `tac` is not in the forbidden list. The content of the secret key is printed to your screen.

---

## 🏆 Flag

`CyberSec_PAF{CyB2rTéChdAY3.ZErO}`
