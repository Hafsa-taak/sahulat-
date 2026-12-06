import hashlib
import hmac
import os


class User:
    ITERATIONS = 100_000

    def __init__(self, user_id, full_name, email, phone, area, password_hash, created_at):
        self.user_id = user_id
        self.full_name = full_name
        self.email = email
        self.phone = phone
        self.area = area
        self.password_hash = password_hash
        self.created_at = created_at

    @staticmethod
    def hash_password(plain, salt=None):
        """PBKDF2-SHA256 with a random per-user salt, stored as salt$hash."""
        salt = salt or os.urandom(16).hex()
        digest = hashlib.pbkdf2_hmac("sha256", plain.encode("utf-8"), bytes.fromhex(salt), User.ITERATIONS).hex()
        return f"{salt}${digest}"

    def check_password(self, plain):
        try:
            salt = self.password_hash.split("$", 1)[0]
            return hmac.compare_digest(User.hash_password(plain, salt), self.password_hash)
        except (ValueError, AttributeError):
            return False

    def to_dict(self):
        return dict(self.__dict__)

    @classmethod
    def from_dict(cls, d):
        return cls(d.get("user_id", ""), d.get("full_name", ""), d.get("email", ""), d.get("phone", ""),
                   d.get("area", ""), d.get("password_hash", ""), d.get("created_at", ""))
