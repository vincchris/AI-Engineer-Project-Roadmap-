# Mini Project 13 — Text Analyzer

text = []
print("======== Text Analyzer ==========")
print("Type 'Exit' or space for stoping and return the result")

while True:
  user_input = input(str("Input a Text : ")).strip()

  word_count = len(user_input.split())

  if user_input == "" or user_input.lower == "stop":
    break

if len(user_input) < 0:
  print("============= THE RESULT ==========")
  user_input = print()
  print()