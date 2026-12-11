from analyzer import analyze_sentence

sentence = ""
try:
    analyze_count = analyze_sentence(sentence)
    print(analyze_count)

except ValueError:
    print("Please enter a valid sentence.")

data = {
        "sentence": "I love Python",
        "word_count": 3,
        "character_count": 13,
        "first_word": "I",
        "last_word": "Python" 
    }
print(data["sentence"])
print(data["word_count"])
print(data["last_word"])

from storage import save_result, load_result
save_result(data)
print("데이터 저장 성공!")

loaded_data = load_result()
print(loaded_data)

assert loaded_data == data
print("JSON 데이터 검증 성공!")