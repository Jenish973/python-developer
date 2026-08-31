Menu = {
    "momo": 150,
    "pizza": 500,
    "burger": 250,
    "pasta": 400,
    "salad": 300,
    "soda": 100,
    "water": 50,
}

print("hello sir!!")
print("Welcome to our restaurant")
print("Here is our menu:")

print("Momo:", 150, "\nPizza:", 500, "\nBurger:", 250, "\nPasta:", 400)
print("Salad:", 300, "\nSoda:", 100, "\nWater:", 50)

while True:
    total_price = 0
    choice = input("Please enter the item you want to order (or type 'exit' to finish): ")
    if choice.lower() == 'exit':
        break
    elif choice in Menu:
        quantity = int(input(f"How many {choice}s would you like to order? "))
        total_price = Menu[choice] * quantity
        print(f"Total price for {quantity} {choice}(s): {total_price}")
        print("Thank you for your order!")
        print("Your order will be ready shortly.")
        nxt_choice = input("Would you like to order something else? (yes/no): ")
        if nxt_choice.lower() == 'no':
            break
        if nxt_choice.lower() == 'yes':
            print("Here is our menu again:")
            print("Momo:", 150, "\nPizza:", 500, "\nBurger:", 250, "\nPasta:", 400)
            print("Salad:", 300, "\nSoda:", 100, "\nWater:", 50)
            second_choice = input("Please enter the item you want to order (or type 'exit' to finish): ")
            print("thankyou sir")
            total_price += Menu[second_choice] * int(input(f"How many {second_choice}s would you like to order? "))
            print("your total bill :", total_price)
            break
    else:
        print("Sorry, we don't have that item on the menu.")
        other_choice = input("Would you like to order something else? (yes/no): ")
        if other_choice.lower() == 'no':
            break
        elif other_choice.lower() == 'yes':
            other_item = input("what would you like to order instead?,sir")
            break

finish = input("is your meal complete? (yes/no): ")

if (finish == "yes"):
    print("\nThank you for your order! Your total bill is:", total_price)
    print("\nThank you for visiting our restaurant! We hope to see you again soon.")
    print("have a nice day sir!!")

else:
    print("Please take your time to finish your meal. We will be here when you are ready to pay.")
