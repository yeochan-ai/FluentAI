from analyzer import analyze_sentence

sentence = ""
try:
    analyze_count = analyze_sentence(sentence)
    print(analyze_count)

except ValueError:
    print("Please enter a valid sentence.")