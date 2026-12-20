def encrypt(text, shift):
    """Encrypt lowercase English letters using a Caesar cipher.

    Args:
        text (str): Original text to encrypt.
        shift (int): Number of positions to shift each letter.

    Returns:
        str: Encrypted text with all other characters unchanged.

    Raises:
        TypeError: If text is not iterable or the shift cannot
            be used in the character calculation.

    Example:
        >>> encrypt("hello", 3)
        'khoor'
    """
    result = ""
    for word in text:
        if "a" <= word <= "z":
            new_position = (ord(word) - ord("a") + shift) % 26
            char = chr(new_position + ord("a"))

            result += char
        else:
            result += word
        # print(chr((ord(word) -ord("a")+shift)%26))
    # Implement encryption logic

    return result


def decrypt(text, shift):
    # Implement decryption logic
    return encrypt(text, (shift * -1))


text = "hello"
encryted_text = encrypt(text, 3)

print(encryted_text)
print(decrypt(encryted_text, 3))
