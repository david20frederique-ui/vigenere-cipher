def vigenere_encrypt(message: str, key: str) -> str:
    ciphertext = []
    key = ''.join([c for c in key if c.isalpha()])  # keep only letters
    if not key:
        raise ValueError("Key must contain at least one letter.")

    key_index = 0

    for ch in message:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            m = ord(ch.upper()) - ord('A')

            kch = key[key_index % len(key)].upper()
            k = ord(kch) - ord('A')

            c = (m + k) % 26
            ciphertext.append(chr(base + c))

            key_index += 1
        else:
            ciphertext.append(ch)

    return ''.join(ciphertext)


def vigenere_decrypt(ciphertext: str, key: str) -> str:
    plaintext = []
    key = ''.join([c for c in key if c.isalpha()])
    if not key:
        raise ValueError("Key must contain at least one letter.")

    key_index = 0

    for ch in ciphertext:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            c = ord(ch.upper()) - ord('A')

            kch = key[key_index % len(key)].upper()
            k = ord(kch) - ord('A')

            m = (c - k) % 26
            plaintext.append(chr(base + m))

            key_index += 1
        else:
            plaintext.append(ch)

    return ''.join(plaintext)


# Example usage
if __name__ == "__main__":
    msg = "Meet me at 5 pm!"
    key = "LEMON"

    enc = vigenere_encrypt(msg, key)
    dec = vigenere_decrypt(enc, key)

    print("Original:", msg)
    print("Encrypted:", enc)
    print("Decrypted:", dec)
