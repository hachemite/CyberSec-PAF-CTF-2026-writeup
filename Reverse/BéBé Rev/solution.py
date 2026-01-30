def solve_challenge():
    # 1. The Encrypted Hex String
    encrypted_hex = "222c2a8b31ab38f6410247af4f8256e65e40646f6a677004782a80df85028d8a91ed9a95a380a7abaf4ab3c2bcb6c4a8cdcdd3a2d96fdfd9e566eb52f4abfde6042f0aef108517701c83229627b130b3"
    
    # Convert hex back to list of integers (each is 4 chars/16 bits)
    transformed = [int(encrypted_hex[i:i+4], 16) for i in range(0, len(encrypted_hex), 4)]
    
    flag = ""
    
    # 2. Reverse the logic loop
    for i in range(len(transformed)):
        current_val = transformed[i]
        
        # --- REVERSE STEP 5: Un-Chain (Subtract previous value) ---
        if i > 0:
            # Original: final = (xored + transformed[i-1]) % 65536
            # Inverse: xored = (final - transformed[i-1]) % 65536
            xored = (current_val - transformed[i-1]) % 65536
        else:
            # Original: final = (xored + 7331) % 65536
            # Inverse: xored = (final - 7331) % 65536
            xored = (current_val - 7331) % 65536
            
        # --- REVERSE STEP 4: XOR (XOR is its own inverse) ---
        # Original: xored = multiplied ^ (i * 11)
        multiplied = xored ^ (i * 11)
        
        # --- REVERSE STEP 3: Divide by 13 ---
        # Original: multiplied = added * 13
        # Check if cleanly divisible (sanity check)
        if multiplied % 13 != 0:
            print(f"Error at index {i}: Math doesn't add up!")
            break
        added = multiplied // 13
        
        # --- REVERSE STEP 2: Subtract 42 ---
        # Original: added = shifted + 42
        shifted = added - 42
        
        # --- REVERSE STEP 1: Un-Shift ---
        # Original: shifted = val + (i % 7)
        val = shifted - (i % 7)
        
        # Convert back to character
        flag += chr(val)
        
    print(f"🚩 Decrypted Flag: {flag}")

if __name__ == "__main__":
    solve_challenge()