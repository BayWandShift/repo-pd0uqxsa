"""Tests for stringutils.validators module."""

from src.stringutils.validators import (
    contains_only_digits,
    is_anagram,
    is_palindrome,
    is_valid_email,
)


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_with_spaces(self):
        assert is_palindrome("A man a plan a canal Panama") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_empty_string(self):
        assert is_palindrome("") is True

    def test_single_char(self):
        assert is_palindrome("a") is True


class TestIsAnagram:
    def test_anagram(self):
        assert is_anagram("listen", "silent") is True

    def test_not_anagram(self):
        assert is_anagram("hello", "world") is False

    def test_different_lengths(self):
        assert is_anagram("abc", "abcd") is False

    def test_with_spaces(self):
        assert is_anagram("astronomer", "moon starer") is True


class TestContainsOnlyDigits:
    def test_digits_only(self):
        assert contains_only_digits("12345") is True

    def test_with_letters(self):
        assert contains_only_digits("123abc") is False

    def test_empty_string(self):
        assert contains_only_digits("") is False

    def test_with_spaces(self):
        assert contains_only_digits("1 2 3") is False


class TestIsValidEmail:
    def test_valid_emails(self):
        assert is_valid_email("user@example.com") is True
        assert is_valid_email("name.surname@domain.org") is True
        assert is_valid_email("user+tag@sub.domain.com") is True

    def test_invalid_emails(self):
        assert is_valid_email("not-an-email") is False
        assert is_valid_email("@domain.com") is False
        assert is_valid_email("user@") is False
        assert is_valid_email("") is False
