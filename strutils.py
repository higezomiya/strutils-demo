def is_palindrome(text):
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def count_vowels(text):
    return sum(1 for ch in text.lower() if ch in "aeiou")


def title_case(text):
    return " ".join(word.capitalize() for word in text.split())
