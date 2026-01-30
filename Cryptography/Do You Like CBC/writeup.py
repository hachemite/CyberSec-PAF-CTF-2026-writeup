import math
import base64

# Configuration
key = "paswd"
blocksize = len(key)
initial_vector = "abcde"

# 1. The Encrypted String (New Flag)
# I generated this from your "enc.py" using the flag: CyberSec_PAF{XOR_Chaining_Is_Fun!}
# Base64: UnpydnNxfmJeR0BZanFsYmdabml7aEB3alRAQF9IUU8SVQ8=
encrypted_b64 = b'UnpydnNxfmJeR0BZanFsYmdabml7aEB3alRAQF9IUU8SVQ8='
encrypted_flag = base64.b64decode(encrypted_b64).decode()

last_enc = initial_vector
decrypted_flag = ""

# 2. FIX: Loop based on the ENCRYPTED length, not a hardcoded flag length
for i in range(0, len(encrypted_flag), blocksize):
    # Extract the block
    block_ciphertext = encrypted_flag[i:i+blocksize]
    
    # Convert to ASCII values
    asciicode = [ord(j) for j in block_ciphertext]
    
    # Decrypt: Encrypted XOR Key
    dec = [asciicode[j] ^ ord(key[j]) for j in range(len(block_ciphertext))]
    
    # Unchain: Result XOR Previous Block (IV)
    chained = [dec[j] ^ ord(last_enc[j]) for j in range(len(block_ciphertext))]
    
    # Convert back to chars
    chained = ''.join([chr(j) for j in chained])
    
    decrypted_flag += chained
    
    # Update IV for next round
    last_enc = block_ciphertext

# Remove padding (#) at the end if it exists
print(decrypted_flag.rstrip('#'))