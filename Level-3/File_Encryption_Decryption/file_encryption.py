"""Codveda Level 3 - Basic File Encryption/Decryption.

This project uses a Caesar cipher to encrypt and decrypt text files.
The Caesar cipher is for learning only; it is not secure for confidential data.
"""

# Import Path so Python can work with file names and folder locations.
from pathlib import Path

# Store the number of letters in the English alphabet.
ALPHABET_SIZE = 26


# Define a function that encrypts or decrypts a message.
def caesar_cipher(message: str, shift: int, mode: str) -> str:
    # Create an empty list that will collect the converted characters.
    transformed_characters = []

    # Keep the shift between 0 and 25, even if the user enters a larger number.
    normalized_shift = shift % ALPHABET_SIZE

    # Visit every character in the message, one character at a time.
    for character in message:
        # Check whether the character is an uppercase English letter.
        if "A" <= character <= "Z":
            # Use uppercase A as the starting point for the letter's position.
            alphabet_start = ord("A")

        # Otherwise, check whether the character is a lowercase English letter.
        elif "a" <= character <= "z":
            # Use lowercase a as the starting point for the letter's position.
            alphabet_start = ord("a")

        # Handle characters that are not English letters.
        else:
            # Keep spaces, numbers, punctuation, and symbols unchanged.
            transformed_characters.append(character)

            # Skip the remaining steps and continue with the next character.
            continue

        # Convert the current letter into a position from 0 to 25.
        original_position = ord(character) - alphabet_start

        # Check whether the selected operation is encryption.
        if mode == "encrypt":
            # Move the letter forward and use modulo to wrap around after Z.
            new_position = (original_position + normalized_shift) % ALPHABET_SIZE

        # Otherwise, perform decryption.
        else:
            # Move the letter backward and use modulo to wrap around before A.
            new_position = (original_position - normalized_shift) % ALPHABET_SIZE

        # Convert the new alphabet position back into a character.
        transformed_character = chr(alphabet_start + new_position)

        # Add the converted character to the result list.
        transformed_characters.append(transformed_character)

    # Join all converted characters into one complete message and return it.
    return "".join(transformed_characters)


# Define the main function that controls the file-encryption application.
def main() -> None:
    # Display the application heading.
    print("===== FILE ENCRYPTION / DECRYPTION =====")

    # Display the option for encrypting a text file.
    print("1. Encrypt a text file")

    # Display the option for decrypting a text file.
    print("2. Decrypt a text file")

    # Ask the user to choose encryption or decryption.
    choice = input("Choose an option (1 or 2): ").strip()

    # Check whether the user selected the encryption option.
    if choice == "1":
        # Store the operation name that the cipher function expects.
        mode = "encrypt"

    # Check whether the user selected the decryption option.
    elif choice == "2":
        # Store the operation name that the cipher function expects.
        mode = "decrypt"

    # Handle any menu choice other than 1 or 2.
    else:
        # Tell the user that the menu choice is invalid.
        print("Invalid choice. Please select 1 or 2.")

        # Stop the program because no valid operation was selected.
        return

    # Ask for the text-file path and remove spaces and optional quotation marks.
    file_name = input("Enter the path to your text file: ").strip().strip('"').strip("'")

    # Convert the entered file name into a Path object.
    source_path = Path(file_name)

    # Check whether the file exists at the supplied path.
    if not source_path.exists():
        # Tell the user that the selected file could not be found.
        print("File not found. Check the file name and path, then try again.")

        # Stop because there is no source file to process.
        return

    # Check whether the supplied path points to a file rather than a folder.
    if not source_path.is_file():
        # Explain that the selected path is not a file.
        print("The selected path is not a file.")

        # Stop because a folder cannot be processed as a text file.
        return

    # Begin error handling for reading, transforming, and writing the file.
    try:
        # Ask how many positions each letter should move in the alphabet.
        shift_text = input("Enter the shift number (for example, 3): ").strip()

        # Convert the user's shift from text into an integer.
        shift = int(shift_text)

        # Read all the original text using UTF-8 character encoding.
        original_content = source_path.read_text(encoding="utf-8")

        # Encrypt or decrypt the text using the selected shift and mode.
        transformed_content = caesar_cipher(original_content, shift, mode)

        # Check whether the selected operation is encryption.
        if mode == "encrypt":
            # Add an encrypted_ prefix to create a separate output file name.
            output_name = f"encrypted_{source_path.name}"

        # Otherwise, create a file name for the decrypted result.
        else:
            # Add a decrypted_ prefix to identify the restored text file.
            output_name = f"decrypted_{source_path.name}"

        # Place the new output file in the same folder as the source file.
        output_path = source_path.with_name(output_name)

        # Write the transformed text to the new file using UTF-8 encoding.
        output_path.write_text(transformed_content, encoding="utf-8")

        # Tell the user where the new file has been saved.
        print(f"File processed successfully: {output_path}")

    # Handle a shift value that cannot be converted into a whole number.
    except ValueError:
        # Ask the user to enter a valid integer such as 3.
        print("Invalid shift. Please enter a whole number, such as 3.")

    # Handle file-access problems and text-encoding problems.
    except (OSError, UnicodeError) as error:
        # Display details about the file error.
        print(f"File error: {error}")


# Check whether this Python file is being run directly.
if __name__ == "__main__":
    # Start the file-encryption application.
    main()
