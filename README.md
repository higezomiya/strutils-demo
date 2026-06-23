# strutils

Small collection of string helper functions for Python.

## Functions

- `is_palindrome(text)` - check if a string is a palindrome, ignoring case and non-alphanumeric characters.
- `count_vowels(text)` - count the number of vowels in a string.
- `title_case(text)` - convert a string to title case.

## Usage

```python
from strutils import is_palindrome, count_vowels, title_case

is_palindrome("A man a plan a canal Panama")  # True
count_vowels("Hello World")  # 3
title_case("hello world")  # "Hello World"
```

## Testing

```
pytest
```
