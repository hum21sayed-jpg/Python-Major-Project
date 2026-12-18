import hashlib
import hmac


def generate_hash(password):

    password_bytes = password.encode("utf-8")

    hash_object = hashlib.sha256(password_bytes)

    return hash_object.hexdigest()


def verify_password(password, stored_hash):

    entered_hash = generate_hash(password)

    return hmac.compare_digest(
        entered_hash,
        stored_hash
    )