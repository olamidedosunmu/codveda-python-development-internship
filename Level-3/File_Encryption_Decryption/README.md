# Basic File Encryption/Decryption

**Codveda Technologies — Python Development Internship**  
**Level 3 project**

## Overview

This command-line program encrypts and decrypts text files using a Caesar cipher. The user selects an operation, provides a text-file path, and enters a shift value. The program writes the transformed content to a new file and leaves the source file unchanged.

## Features

- Encrypt a text file using a user-selected shift.
- Decrypt a text file using the same shift.
- Preserve uppercase and lowercase letters.
- Keep spaces, numbers, punctuation, and other non-English-letter characters unchanged.
- Save the result as a separate output file.
- Handle invalid menu choices, missing files, invalid shift values, and file/encoding errors.

## Requirements

- Python 3
- No third-party packages are required.

## How to run

1. Open a terminal in this folder.
2. Run:

   ```bash
   python file_encryption.py
   ```

3. Select `1` to encrypt or `2` to decrypt.
4. Enter the path to a text file, such as `sample_message.txt`.
5. Enter the shift used for encryption (for example, `3`). Use the same shift when decrypting.

The program creates `encrypted_<filename>` or `decrypted_<filename>` in the same folder as the source file.

## Test example

The included `sample_message.txt` can be used for a first test. Encrypt it with a shift of `3`, then decrypt the generated encrypted file with the same shift. The decrypted content should match the original sample.

## Security note

The Caesar cipher is a simple historical cipher included for learning and demonstration. It is not secure encryption and must not be used to protect passwords, personal information, or confidential files. Real applications should use a modern authenticated encryption method such as Fernet from the `cryptography` package.
