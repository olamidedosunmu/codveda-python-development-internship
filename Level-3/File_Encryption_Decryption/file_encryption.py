"""Codveda Level 3 - Basic File Encryption/Decryption.

This learning project uses a Caesar cipher to transform text files.
A Caesar cipher is educational only and must not be used to protect
confidential or sensitive information.
"""

from pathlib import Path  # Import Path so the program can locate and create files.

ALPHABET_SIZE = 26  # Store the number of letters in the English alphabet.


def caesar_cipher(message: str, shift: int, mode: str) -> str:  # Define a function that encrypts or decrypts a message.
    transformed_characters = []  # Create an empty list to collect the transformed characters.
    normalized_shift = shift % ALPHABET_SIZE  # Keep the shift within the range of 0 to 25.

    for character in message:  # Visit every character in the original text, one at a time.
        if "A" <= character <= "Z":  # Check whether the character is an uppercase English letter.
            alphabet_start = ord("A")  # Use the Unicode value of uppercase A as the starting point.
        elif "a" <= character <= "z":  # Check whether the character is a lowercase English letter.
            alphabet_start = ord("a")  # Use the Unicode value of lowercase a as the starting point.
        else:  # Handle spaces, numbers, punctuation, and other non-English-letter characters.
            transformed_characters.append(character)  # Keep non-letter characters exactly as they are.
            continue  # Skip the letter-shifting steps and move to the next character.

        original_position = ord(character) - alphabet_start  # Convert the letter into a position from 0 to 25.

        if mode == "encrypt":  # Check whether the user selected encryption.
            new_position = (original_position + normalized_shift) % ALPHABET_SIZE  # Move the letter forward and wrap after Z.
        else:  # The other accepted mode is decryption.
            new_position = (original_position - normalized_shift) % ALPHABET_SIZE  # Move the letter backward and wrap before A.

        transformed_character = chr(alphabet_start + new_position)  # Convert the new alphabet position back into a letter.
        transformed_characters.append(transformed_character)  # Add the transformed letter to the result list.

    return "".join(transformed_characters)  # Join all collected characters into one complete string.


def main() -> None:  # Define the main function that controls the application.
    print("===== FILE ENCRYPTION / DECRYPTION =====")  # Display the application title.
    print("1. Encrypt a text file")  # Show the encryption option.
    print("2. Decrypt a text file")  # Show the decryption option.

    choice = input("Choose an option (1 or 2): ").strip()  # Ask the user to select an operation.

    if choice == "1":  # Check whether the user selected encryption.
        mode = "encrypt"  # Store the operation name used by the cipher function.
    elif choice == "2":  # Check whether the user selected decryption.
        mode = "decrypt"  # Store the operation name used by the cipher function.
    else:  # Handle any menu choice other than 1 or 2.
        print("Invalid choice. Please select 1 or 2.")  # Explain that the menu choice is not valid.
        return  # Stop the application because no valid operation was selected.

    file_name = input("Enter the path to your text file: ").strip().strip('"').strip("'")  # Collect the path and remove optional quotation marks.
    source_path = Path(file_name)  # Convert the entered path into a Path object.

    if not source_path.exists():  # Check whether the file exists at the supplied path.
        print("File not found. Check the file name and path, then try again.")  # Tell the user that the source file cannot be located.
        return  # Stop because there is no file to process.

    if not source_path.is_file():  # Check that the path points to a file rather than a folder.
        print("The selected path is not a file.")  # Explain why the selected path cannot be processed.
        return  # Stop because the selected path is not a text file.

    try:  # Start a block for file reading, transformation, and file writing.
        shift_text = input("Enter the shift number (for example, 3): ").strip()  # Ask how many alphabet positions to shift.
        shift = int(shift_text)  # Convert the shift entered by the user into an integer.

        original_content = source_path.read_text(encoding="utf-8")  # Read all text from the selected file using UTF-8 encoding.
        transformed_content = caesar_cipher(original_content, shift, mode)  # Encrypt or decrypt the text using the selected mode.

        if mode == "encrypt":  # Check whether the program is encrypting the file.
            output_name = f"encrypted_{source_path.name}"  # Prefix the original file name to identify the encrypted copy.
        else:  # Handle the decryption operation.
            output_name = f"decrypted_{source_path.name}"  # Prefix the original file name to identify the decrypted copy.

        output_path = source_path.with_name(output_name)  # Create the output path in the same folder as the source file.
        output_path.write_text(transformed_content, encoding="utf-8")  # Save the transformed text as a new UTF-8 text file.

        print(f"File processed successfully: {output_path}")  # Show the user where the new file was saved.

    except ValueError:  # Handle a shift value that cannot be converted into an integer.
        print("Invalid shift. Please enter a whole number, such as 3.")  # Ask the user to provide a valid numeric shift.
    except (OSError, UnicodeError) as error:  # Handle file access problems or text encoding problems.
        print(f"File error: {error}")  # Display the reason the file could not be processed.


if __name__ == "__main__":  # Check whether this file is being run directly.
    main()  # Start the application when the user runs this Python file.
