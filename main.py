from storage import save_result
from analyzer import analyze_sentence

print("Welcome to Fluent Ai")  
print("Type 'exit' to quit.")

while True:
    sentence = input("Enter an english sentence: ") 
    if sentence.lower() == "exit":
        print("Goodbye!")
        break

    try:
        result = analyze_sentence(sentence)
        
        print("Your sentence:" , sentence)
        print("Character count:" , result["character_count"])
        print("Word count:" , result["word_count"])
        print("First word:", result["first_word"])
        print("Last word:", result["last_word"])

        save_result(result)
        print("Analysis saved successfully!")
    
    except ValueError as e:
        print(e)

        