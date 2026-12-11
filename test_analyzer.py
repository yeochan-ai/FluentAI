from analyzer import count_words, count_characters,get_first_word, get_last_word

result = count_words("I love Python")

assert result == 3

print("단어 개수 테스트 성공!")

result = count_characters("I love Python")

assert result == 13

print("글자 계수 테스트 성공!")

result = get_first_word("I love Python")

assert result == "I"

print("첫 번째 단어 테스트 성공!")

result = get_last_word("I love Python")

assert result == "Python"

print("마지막 단어 테스트 성공!")

result = count_words("")

assert result == 0

print("빈 문자열 테스트 성공!")

result = count_words("     ")

assert result == 0

print("공백만 있는 문자열의 단어 개수 테스트 성공!")

result = count_words("Hello")

assert result == 1

print("Hello의 단어 개수 테스트 성공!")

result = count_words("I     love     Python")

assert result == 3

print("I love Python의 단어 개수 테스트 성공!")