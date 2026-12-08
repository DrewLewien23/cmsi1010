import random
import sys

guesses = 0

for i in range (1000):
  secret_number = random.randint(1, 1000)

  response = input("Please guess a number! Type 'bye' or 'exit' to quit the program ")

  while True: 
    
    if str(response) == "bye":
      print("Goodbye!")
      sys.exit()

    if str(response) == "exit":
      print("Goodbye!")
      sys.exit()

    if not response.isdigit():
      print("Please enter a valid number")
      break

    if int(response) > secret_number:
      print("Too high!")
      response = input("Please guess a number! Type 'bye' or 'exit' to quit the program ")
      guesses += 1

    if int(response) < secret_number:
      print("Too low!")
      response = input("Please guess a number! Type 'bye' or 'exit' to quit the program ")
      guesses += 1

    if int(response) == secret_number:
      print("Congratulations! You guessed the number!")
      print("It took you", guesses, "guesses")
      guesses = 0
      break