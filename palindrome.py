def is_palindrome(text):
    
    cleaned = text.lower().replace(" ", "")
    
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    
    word = "madam"
    
    print(is_palindrome(word))