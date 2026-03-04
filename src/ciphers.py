def atbash_cipher(text):
    result = ''
    for char in text:
        if char.isalpha():
            if char.islower():
                result += chr(219 - ord(char))
            else:
                result += chr(155 - ord(char))
        else:
            result += char
    return result


def caesar_cipher(text, shift, encrypt=True):
    result = ''
    for char in text:
        if char.isalpha():
            shift_amount = shift if encrypt else -shift
            start = ord('a') if char.islower() else ord('A')
            result += chr((ord(char) - start + shift_amount) % 26 + start)
        else:
            result += char
    return result


def vigenere_cipher(text, key, encrypt=True):
    result = []
    key_index = 0
    key = key.lower()
    
    for char in text:
        if char.isalpha():
            shift = ord(key[key_index]) - ord('a')
            shift = shift if encrypt else -shift
            start = ord('a') if char.islower() else ord('A')
            result.append(chr((ord(char) - start + shift) % 26 + start))
            key_index = (key_index + 1) % len(key)
        else:
            result.append(char)
    
    return ''.join(result)