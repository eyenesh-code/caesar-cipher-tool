"""
test_caesar_cipher.py

Basic unit tests for caesar_cipher.py.
Run with: python -m unittest discover tests
(or: pytest, if installed)
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from caesar_cipher import caesar_encrypt, caesar_decrypt


class TestCaesarCipher(unittest.TestCase):

    def test_basic_encrypt(self):
        self.assertEqual(caesar_encrypt("HELLO", 3), "KHOOR")

    def test_basic_decrypt(self):
        self.assertEqual(caesar_decrypt("KHOOR", 3), "HELLO")

    def test_lowercase(self):
        self.assertEqual(caesar_encrypt("hello", 3), "khoor")

    def test_mixed_case(self):
        self.assertEqual(caesar_encrypt("Hello World", 3), "Khoor Zruog")

    def test_wraparound(self):
        self.assertEqual(caesar_encrypt("XYZ", 3), "ABC")

    def test_non_alpha_preserved(self):
        self.assertEqual(caesar_encrypt("Attack at Dawn! 123", 3), "Dwwdfn dw Gdzq! 123")

    def test_negative_shift(self):
        self.assertEqual(caesar_encrypt("ABC", -1), "ZAB")

    def test_shift_larger_than_26(self):
        self.assertEqual(caesar_encrypt("ABC", 29), caesar_encrypt("ABC", 3))

    def test_round_trip(self):
        message = "The Quick Brown Fox Jumps Over the Lazy Dog!"
        for shift in range(0, 26):
            encrypted = caesar_encrypt(message, shift)
            self.assertEqual(caesar_decrypt(encrypted, shift), message)


if __name__ == "__main__":
    unittest.main()
