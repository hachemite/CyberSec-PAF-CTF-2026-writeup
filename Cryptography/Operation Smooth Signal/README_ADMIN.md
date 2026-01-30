# Smooth Criminal - Admin Guide

## Challenge Info
* **Name:** Operation Smooth Signal
* **Difficulty:** Hard
* **Goal:** Solve Discrete Logarithm using Pohlig-Hellman attack.

## How to Deploy
1. Open `signal_generator.py` and change the `FLAG` if you want.
2. Run `python3 signal_generator.py`.
3. It will create a file named `intercepted_signal.txt`.
4. **Upload `intercepted_signal.txt`** to the CTFd challenge as a downloadable file.

## Why is it obfuscated?
We renamed `p`, `g`, and `A` to `SECURE_CHANNEL_ID`, `BASE_FREQ`, and `SESSION_TOKEN`. 
This stops AI chatbots from immediately recognizing it as Diffie-Hellman. Students must realize that `SECURE_CHANNEL_ID` is a Prime Number to solve it.