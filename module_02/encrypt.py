def encrypt(text, shift):
    result = ""
    for word in text:
        new_position=((ord(word) -ord("a")+shift)%26)
        char = chr(new_position+ord("a"))
        
        result+=char
        # print(chr((ord(word) -ord("a")+shift)%26))
    # Implement encryption logic

    return result


def decrypt(text, shift):
    # Implement decryption logic
    return encrypt(text ,(shift*-1))

text = 'hello'
encryted_text=encrypt(text,3)

print(encryted_text)
print(decrypt(encryted_text,3))