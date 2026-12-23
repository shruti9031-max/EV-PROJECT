
from pwdlib import PasswordHash

# Argon2id password hashing configuration
password_hash = PasswordHash.recommended()


def hash_password(password: str) -> str:
    """
    Convert plain password into a secure Argon2id hash.
    """
    return password_hash.hash(password)


def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:
    """
    Verify entered password against stored password hash.
    """
    return password_hash.verify(
        plain_password,
        hashed_password
    )
