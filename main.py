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
        print("Your sentence:" , sentence)
        print("Character count:" ,len(sentence))
        print("Word count:" , len(sentence.split()))