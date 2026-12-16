from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

# случаен ключ; в реална система идва от key management, не от кода
K = get_random_bytes(32)
TAG_LEN = 16


def encrypt(pt: bytes, aad=b''):
    nonce = get_random_bytes(12)  # нов за всяко шифроване
    cipher = AES.new(K, AES.MODE_GCM, nonce=nonce)
    cipher.update(aad)
    ct, tag = cipher.encrypt_and_digest(pt)
    return K, nonce, ct + tag


def decrypt(key, nonce, ct, aad=b''):
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    cipher.update(aad)
    # хвърля ValueError при подменени ct, tag, nonce или aad
    return cipher.decrypt_and_verify(ct[:-TAG_LEN], ct[-TAG_LEN:])
