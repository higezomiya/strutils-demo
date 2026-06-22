from strutils import is_palindrome, count_vowels, title_case


def test_is_palindrome_true():
    assert is_palindrome("A man a plan a canal Panama")


def test_is_palindrome_false():
    assert not is_palindrome("hello")


def test_is_palindrome_empty_string():
    assert is_palindrome("")


def test_count_vowels():
    assert count_vowels("Hello World") == 3


def test_title_case():
    assert title_case("hello world") == "Hello World"
