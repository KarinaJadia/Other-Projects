# for image generating and reading

def read_image(image):
    # reads image given its name and returns the bytes
    with open(image, 'rb') as f:
        return f.read()

def upload_image(image, bytes):
    # uploads the image modified with the bytes added to the end
    with open(f'modified-{image}', "wb") as file:
        file.write(bytes)

def gen_message(message):
    # returns [message];[len of message]
    return (message + ';' + str(len(message))).encode()

def decrypt_len(image): 
    # gets the length of the encrypted message to know how much to capture to decrypt
    l = ''
    bytes = str(read_image(image))

    for i in reversed(range(len(bytes))):
        l = bytes[i] + l
        if bytes[i] == ';':
            break

    final = int(l[1:-1]) # to get rid of the ; at the beginning and the ' at the end
    return final, len(str(final)) + 1 # length + 1 to account for encoded ;

def get_bits(image, l):
    # takes the image and length of message and returns the encrypted bits
    bytes = str(read_image(image))
    return bytes[len(bytes) - l[0] - l[1] - 1: len(bytes) - l[1] - 1] # like don't even ask

# for text encryption

def text_to_binary(text):
    return ''.join(f"{ord(c):08b}" for c in text)

def binary_to_text(binary_str):
    chars = [binary_str[i:i+8] for i in range(0, len(binary_str), 8)]
    return ''.join(chr(int(b, 2)) for b in chars)

def encrypt_binary(binary_str, key):
    # XOR with k1
    # Left shift by k2 bits (modulo 8)
    # XOR with k3
    # Right shift by k4 bits (modulo 8)
    # k1, k2, k3, k4 = key
    k1, k2, k3, k4 = key
    encrypted = ""
    for i in range(0, len(binary_str), 8):
        byte = binary_str[i:i+8]
        if len(byte) < 8:
            byte = byte.ljust(8, '0')
        b = int(byte, 2)

        b ^= k1
        b = ((b << k2) | (b >> (8 - k2))) & 0xFF
        b ^= k3
        b = ((b >> k4) | (b << (8 - k4))) & 0xFF

        encrypted += f"{b:08b}"
    return encrypted

def decrypt_binary(encrypted_binary, key):
    k1, k2, k3, k4 = key
    decrypted = ""
    for i in range(0, len(encrypted_binary), 8):
        byte = encrypted_binary[i:i+8]
        if len(byte) < 8:
            byte = byte.ljust(8, '0')
        b = int(byte, 2)

        b = ((b << k4) | (b >> (8 - k4))) & 0xFF
        b ^= k3
        b = ((b >> k2) | (b << (8 - k2))) & 0xFF
        b ^= k1

        decrypted += f"{b:08b}"
    return decrypted

# encryption and decryption flows

def encrypt():
    image = input('image to modify: ')
    message = input('message to encode: ')
    key = tuple([int(i) for i in input('key: ')])
    message = text_to_binary(message)
    encrypted_message = encrypt_binary(message, key)
    upload_image(image, read_image(image) + gen_message(encrypted_message))
    return 'done'

def decrypt():
    image = input('image to decrypt: ')
    key = tuple([int(i) for i in input('key: ')])
    length = decrypt_len(image)
    bits = get_bits(image, length)
    decrypted = decrypt_binary(bits, key)
    final_message = binary_to_text(decrypted)
    print(final_message)
    return final_message

if __name__ == "__main__":
    encrypt()
    decrypt()
