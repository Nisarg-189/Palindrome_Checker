def get_input():
    word =  input("Enter your word: ")
    return word

def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]

def main():
    word = get_input()
    if is_palindrome(word):
        print(f"{word} is a palindrome.")
    else:
        print(f"{word} is not a palindrome.")


if __name__ == "__main__":
    main()

