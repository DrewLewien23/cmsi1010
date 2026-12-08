import random
import sys

while True:
  print("Welcome to madlibs! Please answer the questions and you will get three madlibs!")

  adjective = input("please enter an adjective ") 
  creature = input("please enter a creature ")
  weapon = input("please enter a weapon ")
  dessert = input("please enter a dessert ")
  adverb = input("please enter an adverb ")
  verb = input("please enter a verb ")
  noun = input("please enter a noun ")
  place = input("please enter a place ")

  if len(adjective or creature or weapon or dessert or adverb or verb or noun or place) > 30:
    print("too long!")
    break

  templates = [
    {
      "text": f"A {adjective} ghost is behind you!", 
      "Author": "rtoal"
    }, 
    {
      "text": f"Some {adjective} {creature} with a {weapon} is eating {dessert}.",
      "Author": "rtoal"
    },
    {
      "text": f"Look! There is a {adverb} {adjective} {verb} a {noun} in {place}.",
      "Author": "The whole class"
    }, 
    {
      "text": f"Watch out for the {creature}! It's headed towards {place}.", 
      "Author": "drew" 
    }, 
    {
      "text": f"The {adjective} {weapon} killed the biiiig {creature}.", 
      "Author": "drew"
    },
    {
      "text": f"You ate {dessert} at {place}.",
      "Author": "drew"
    },
    {
      "text": f"Look at the {noun} that is lowkey {adjective}. Run! Do it {adverb}!",
      "Author": "drew"
    },
    {
      "text": f"GET OUT OF THERE! IT'S A {creature}!!",
      "Author": "drew"
    },
    {
      "text": f"That {place} is {adjective}.",
      "Author": "drew"
    },
    {
      "text": f"I bet you wish you got a madlib, didn't you?",
      "Author": "drew"
    },
  ]

  for i in range(3):
    current_template = random.choice(templates)
    print(current_template) 

  print()

  again = input("do you want to play again? ")

  yes_answers = {"yes", "si", "oui", "yup", "bet", "yep", "Y", "y"}

  if again in yes_answers:
    print()
    print("Playing again!")
  else: 
    print("Thanks for playing!")
    break