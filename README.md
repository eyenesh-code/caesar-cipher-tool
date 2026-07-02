# Caesar Cipher Tool 🔐

A Python implementation of the classical **Caesar Cipher** — a substitution
cipher that shifts each letter of a message by a fixed number of positions
in the alphabet. This project allows users to **encrypt** and **decrypt**
messages, and includes a **brute-force cracker** to demonstrate why this
cipher is not secure by modern standards.

## 📖 Background

The Caesar Cipher is one of the earliest known encryption techniques,
historically attributed to Julius Caesar for secure military communication.
While it's far too weak for real-world use today, it's a foundational
exercise for understanding:

- Substitution ciphers and encryption keys
- Modular arithmetic (alphabet wraparound)
- Why simple ciphers are vulnerable to brute-force and frequency analysis

## ✨ Features

- 🔒 Encrypt any message with a custom shift value
- 🔓 Decrypt messages back to plaintext
- 🧮 Preserves letter case and leaves numbers/punctuation untouched
- 🕵️ Brute-force mode — tries all 25 possible shifts to crack a message
- ✅ Fully unit tested

## 🛠️ How It Works

Each letter is shifted forward (encryption) or backward (decryption) in the
alphabet by the shift value, wrapping around using modulo 26.

```
Plaintext:   HELLO
Shift:       3
Ciphertext:  KHOOR
```

## 🚀 Getting Started

### Prerequisites
- Python 3.7 or higher

### Installation

```bash
git clone https://github.com/<your-username>/caesar-cipher-tool.git
cd caesar-cipher-tool
```

No external dependencies needed — uses only the Python standard library.

### Usage

Run the CLI tool:

```bash
python main.py
```

You'll see a menu:

```
===== Caesar Cipher Tool =====
1. Encrypt a message
2. Decrypt a message
3. Brute-force crack a message (educational)
4. Exit
```

### Example

```
Choose an option (1-4): 1
Enter the message to encrypt: Attack at dawn
Enter shift value (e.g. 3): 3

Encrypted message: Dwwdfn dw gdzq
```

## 🧪 Running Tests

```bash
python -m unittest discover tests
```

Or with pytest:

```bash
pytest tests/
```

## 📂 Project Structure

```
caesar-cipher-tool/
├── caesar_cipher.py      # Core encryption/decryption logic
├── main.py                # CLI entry point
├── tests/
│   └── test_caesar_cipher.py
├── README.md
├── LICENSE
└── .gitignore
```

## ⚠️ Security Disclaimer

The Caesar Cipher is **not secure** and should never be used to protect
real, sensitive information. It has only 25 possible keys, making it
trivially breakable by brute force in milliseconds, and it's also
vulnerable to frequency analysis since the underlying letter patterns of
the original language remain visible. This project is intended purely for
**educational purposes** — to understand the fundamentals of classical
cryptography before moving on to modern algorithms like AES or RSA.

## 📜 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

## 🙋 Inesh Thakur

Built as part of a cybersecurity coursework assignment (Task 01: Caesar Cipher).
