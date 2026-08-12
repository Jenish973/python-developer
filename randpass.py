import random

target = random.randint(1, 100)
print("any number between 1 and 100")
i = 1

while True:
    user_choice = int(input("enter any number:"))
    if (user_choice == target):
        print("you guessed it correctly")
        break
    elif (user_choice > target):
        print("your guess was to big, Take smaller guess")
    elif (user_choice < target):
        print("your guess was to small, Take a bigger guess")
    else:
        print("wrong input")
    i += 1

print("No. of tries:", i)
print("<---You Won--->")
