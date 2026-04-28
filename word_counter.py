def count_words(text):
    
    words = text.split()
    
    return len(words)


if __name__ == "__main__":
    
    sentence = "Python is simple and powerful"
    
    print("Word Count:", count_words(sentence))