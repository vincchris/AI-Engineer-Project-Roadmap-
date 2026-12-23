# Mini Project 13 — Text Analyzer
print("======== Text Analyzer ==========")
print("Type 'Exit' or space for stoping and return the result")

while True:
  user_input = input(str("Input a Text : ")).strip()

  vowels = ['a', 'i', 'u', 'e', 'o']
  count = 0
  consonant = 0

  for c in user_input.lower():
    if c in vowels:
      count += 1
    else:
      consonant += 1

  character_count = len(user_input)

  word_count = user_input.split()
  word_list = len(word_count)

  if user_input == "" or user_input.lower == "stop":
    break


print("============= THE RESULT ==========")
print(f"Character of Count Is : {character_count}")
print(f"Word of Count Is : {word_list}")
print(f"Vowels Count : {count}")
print(f"Consonant Count : {consonant}")