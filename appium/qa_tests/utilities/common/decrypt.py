import argparse
import base64
import os
import sys

"""
Скрипт для кодирования/декодирования произвольных строк при помощи SURFWAX_TOKEN.
Использование:
    - Запустить в интерактивном режиме через IDE (run) и следовать инструкциям
    - Запустить через терминал командой вида `python utilities/common/decrypt.py command input --token $SW_TOKEN`
"""


def encrypt_string(string_to_encrypt: str):
    data_decrypt = os.environ.get('DATA_DECRYPT')
    if not data_decrypt:
        raise Exception('Токен пуст (или отсутствует). Проверьте токен!')
    key = data_decrypt.encode('utf-8')
    bytes_to_encrypt = string_to_encrypt.encode('utf-8')
    encrypted_bytes = bytearray()
    for byte in range(len(bytes_to_encrypt)):
        encrypted_char = bytes_to_encrypt[byte] ^ key[byte % len(key)]
        encrypted_bytes.append(encrypted_char)
    encoded_bytes = base64.b64encode(encrypted_bytes)
    encrypted_string = encoded_bytes.decode('utf-8')
    return encrypted_string


def decrypt_string(encrypted_string: str, data_decrypt: str = None):
    if not data_decrypt:
        data_decrypt = os.environ.get('DATA_DECRYPT')
    if not data_decrypt:
        raise Exception('Токен пуст (или отсутствует). Проверьте токен!')
    key = data_decrypt.encode('utf-8')
    encoded_string = encrypted_string.encode('utf-8')
    decoded_bytes = base64.b64decode(encoded_string)
    decrypted_bytes = bytearray()
    for byte in range(len(decoded_bytes)):
        decrypted_char = decoded_bytes[byte] ^ key[byte % len(key)]
        decrypted_bytes.append(decrypted_char)
    decrypted_string = decrypted_bytes.decode('utf-8')
    return decrypted_string


def change_crypting_code(passwords_to_change: list[str], old_token: str):
    """Чисто технический метод при необходимости перекодировать массово пароли, используется чисто локально"""
    results = []
    for password in passwords_to_change:
        decrypted = decrypt_string(password, data_decrypt=old_token)
        encoded_again = encrypt_string(decrypted)
        results.append((password, encoded_again))
    return results


def main():
    if len(sys.argv) <= 1:
        print('No command-line arguments detected. Switching to interactive mode')
        command = input('Enter command ("encrypt"/"e" or "decrypt"/"d"): ')
        if command not in {'encrypt', 'decrypt', 'e', 'd'}:
            print('Invalid command. Use "encrypt", "e" or "decrypt", "d".')
            sys.exit(1)
        input_str = input('Enter the input string: ')
        os.environ['DATA_DECRYPT'] = os.getenv('DATA_DECRYPT', input('Enter the token (surfwax token): '))
    else:
        parser = argparse.ArgumentParser(description='Encode or decode a string using encrypt/decrypt functions.')
        parser.add_argument(
            'command', choices=['encrypt', 'e', 'decrypt', 'd'], help='Function to call: encrypt/e or decrypt/d'
        )
        parser.add_argument('input', help='Input string to process')
        parser.add_argument('--token', help='Optional token string', default=None)

        args = parser.parse_args()

        command = args.command
        os.environ['DATA_DECRYPT'] = os.getenv('DATA_DECRYPT', args.token)
        input_str = args.input

    result = None
    if command in {'encrypt', 'e'}:
        result = encrypt_string(input_str)
    elif command in {'decrypt', 'd'}:
        result = decrypt_string(input_str)

    print(result)


if __name__ == '__main__':
    main()
