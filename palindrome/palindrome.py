def palindrome(word):
    word = word.lower()
    reverse_word = word[::-1]
    if word == reverse_word:
        return True
    else:
        return False
text = input("enter a word you want to check it :")
result = palindrome(text)
if result:
    print("this is palindrome word!!!!")
else:
    print("this is not a palindrome :( ")