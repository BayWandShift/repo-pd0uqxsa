"""String validation utilities."""

import re


def is_palindrome(text: str) -> bool:
    """Check if a string is a palindrome (ignoring case and spaces)."""
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", text).lower()
    return cleaned == cleaned[::-1]


def is_anagram(text1: str, text2: str) -> bool:
    """Check if two strings are anagrams of each other."""
    cleaned1 = re.sub(r"[^a-zA-Z]", "", text1).lower()
    cleaned2 = re.sub(r"[^a-zA-Z]", "", text2).lower()
    return sorted(cleaned1) == sorted(cleaned2)


def contains_only_digits(text: str) -> bool:
    """Check if a string contains only digits."""
    return bool(text) and text.isdigit()


def is_valid_email(email: str) -> bool:
    """Check if a string is a valid email format."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))
