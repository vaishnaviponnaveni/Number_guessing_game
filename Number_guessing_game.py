import random
print("Welcome to Number Guessing Game:")
print("I have selected a random number between 1 and 100")
print("Try to guess it")
num=random.randint(1,100)
tries=0
while True:
    guess=int(input("Enter your Guess:"))
    tries+=1
    if guess<num:
        print("Too Low! Try Again!!")
    elif guess>num:
        print("Too High! Try Again!!")
    else:
        print(f"Correct! You have guessed it in {tries} attempts!")
        break
