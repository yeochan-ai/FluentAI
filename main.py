def analyze_sentence(sentence):
    words = sentence.split()

    result = {
        "character_count": len(sentence),
        "word_count": len(words),
        "first_word": words[0],
        "last_word": words[-1]
    }

    return result

print("Welcome to Fluent Ai")  
print("Type 'exit' to quit.")

while True:
    sentence = input("Enter an english sentence: ") 
    if sentence.lower() == "exit":
        print("Goodbye!")
        break

    if sentence.strip() == "":
        print("Please enter a sentence")

    else: 
        result = analyze_sentence(sentence)

        print("Your sentence:" , sentence)
        print("Character count:" , result["character_count"])
        print("Word count:" , result["word_count"])
        print("First word:", result["first_word"])
        print("Last word:", result["last_word"])