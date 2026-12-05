def sum_list(numbers):
    return sum(numbers)

def count_words(text):
    pass # незнаю


def reverse_text(text):
    return text[::-1]


def is_palindrome(text):
    if text.lower() == text.lower()[::-1]:
        return True
    else:
        return False


def fizzbuzz(n):
    pass # незнаю


print(sum_list([1, 2, 3]))
print(count_words("a b a"))
print(reverse_text("abc"))
print(is_palindrome("Abba"))
print(fizzbuzz(5))