def sum_list(numbers):
    return sum(numbers)

def count_words(text):
    words = text.split()
    counts = {}

    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    return counts


def reverse_text(text):
    return text[::-1]


def is_palindrome(text):
    if text.lower() == text.lower()[::-1]:
        return True
    else:
        return False

def fizzbuzz(n):
    result = []

    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(i)

    return result

print(sum_list([1, 2, 3]))
print(count_words("a b a"))
print(reverse_text("abc"))
print(is_palindrome("Abba"))
print(fizzbuzz(5))