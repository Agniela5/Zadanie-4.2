
def is_palindrome(text: str) -> bool:
    """
    Sprawdza, czy podany tekst jest palindromem.

    Palindrom to słowo, które czytane od lewej do prawej
    i od prawej do lewej brzmi tak samo.

    Args:
        text (str): Tekst do sprawdzenia.

    Returns:
        bool: True jeśli tekst jest palindromem, False w przeciwnym razie.
    """
    return text == text[::-1]

print(is_palindrome("kajak"))
print(is_palindrome("potop"))
print(is_palindrome("python"))



# Opcja z lista slow

words = ["kajak", "potop", "python"]

def is_palindrome2(text: str) -> bool:
    return text == text[::-1]

for word in words:
    print(word, is_palindrome2(word))
   


# 3 Opcja z lista slow

#words = ["kajak", "potop", "python"]

def is_palindrome3(words):
    for text in words:
        print(text == text[::-1])

is_palindrome3(["kajak", "potop", "python"])

