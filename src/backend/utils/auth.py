import hashlib
import secrets
from datetime import datetime, timedelta

# FN-BE-004: Password Hashing Function
# Responsibility: Hash passwords using SHA-256 with salt for secure storage
def hash_password(password: str) -> str:
    """Hash password with SHA-256 and random salt"""
    salt = secrets.token_hex(16)
    password_hash = hashlib.sha256(f"{salt}{password}".encode()).hexdigest()
    return f"{salt}:{password_hash}"

# FN-BE-005: Password Verification Function
# Responsibility: Verify password against stored hash with salt extraction
def verify_password(password: str, stored_hash: str) -> bool:
    """Verify password against stored hash"""
    try:
        salt, password_hash = stored_hash.split(":")
        computed_hash = hashlib.sha256(f"{salt}{password}".encode()).hexdigest()
        return computed_hash == password_hash
    except (ValueError, AttributeError):
        return False

def generate_session_token() -> str:
    """Generate secure random session token"""
    return secrets.token_urlsafe(32)