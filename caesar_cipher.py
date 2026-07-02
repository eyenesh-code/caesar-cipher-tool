"""
caesar_cipher.py

Core logic for the Caesar Cipher: a classical substitution cipher
that shifts each letter in a message by a fixed number of positions
in the alphabet.

Author: <Your Name>
"""

ALPHABET_SIZE = 26


def caesar_encrypt(text: str, shift: int) -> str:
    """
    Encrypts the given text using the Caesar Cipher.

    Each alphabetic character is shifted forward by `shift` positions,
    wrapping around the alphabet. Case is preserved. Non-alphabetic
    characters (spaces, digits, punctuation) are left unchanged.

    Args:
        text: The plaintext message to encrypt.
        shift: Number of positions to shift each letter (can be negative).

    Returns:
        The encrypted ciphertext.
    """
    shift = shift % ALPHABET_SIZE
    result = []

    for char in text:
        if char.isupper():
            shifted = (ord(char) - ord('A') + shift) % ALPHABET_SIZE
            result.append(chr(shifted + ord('A')))
        elif char.islower():
            shifted = (ord(char) - ord('a') + shift) % ALPHABET_SIZE
            result.append(chr(shifted + ord('a')))
        else:
            result.append(char)

    return "".join(result)


def caesar_decrypt(text: str, shift: int) -> str:
    """
    Decrypts the given text using the Caesar Cipher.

    This is the inverse of caesar_encrypt — it simply shifts backward
    by the same amount.

    Args:
        text: The ciphertext message to decrypt.
        shift: The same shift value used during encryption.

    Returns:
        The decrypted plaintext.
    """
    return caesar_encrypt(text, -shift)


def brute_force_crack(ciphertext: str) -> None:
    """
    Educational utility: tries all 25 possible shifts and prints
    the result, demonstrating why the Caesar Cipher is insecure.

    Args:
        ciphertext: The encrypted message to attempt to crack.
    """
    print(f"\nBrute-forcing all possible shifts for: '{ciphertext}'\n")
    for possible_shift in range(1, ALPHABET_SIZE):
        attempt = caesar_decrypt(ciphertext, possible_shift)
        print(f"Shift {possible_shift:>2}: {attempt}")
