def count_words(sentence):
    return len(sentence.split())

def count_characters(sentence):
    return len(sentence)

def get_first_word(sentence):
    words = sentence.split()
    return words[0]

def get_last_word(sentence):
    words = sentence.split()
    return words[-1]

def analyze_sentence(sentence):
    if sentence.strip() =="":
        raise ValueError("Please enter a valid sentence.")
    
    result = {
        "sentence": sentence,
        "word_count": count_words(sentence),
        "character_count": count_characters(sentence),
        "first_word": get_first_word(sentence),
        "last_word": get_last_word(sentence)
    }

    return result



