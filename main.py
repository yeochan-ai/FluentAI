from storage import save_result, load_result
from analyzer import analyze_sentence
from ai_engine import analyze_with_ai

print("Welcome to Fluent Ai")  
print("Type 'exit' to quit.")

while True:
    sentence = input("Enter an english sentence: ") 
    if sentence.lower() == "exit":
        print("Goodbye!")
        break

    if sentence.lower() == "history":
        history = load_result()

        for item in history:
            print(item["sentence"])

        continue 

    try:
        result = analyze_sentence(sentence)
        
        print("Your sentence:" , sentence)
        print("Character count:" , result["character_count"])
        print("Word count:" , result["word_count"])
        print("First word:", result["first_word"])
        print("Last word:", result["last_word"])

        print("\nAI Analysis:")
        ai_result = analyze_with_ai(sentence)
        print(ai_result)
        result["ai+analysis"] = ai_result
        
        save_result(result)
        print("Analysis saved successfully!")
    
    except ValueError as e:
        print(e)

        