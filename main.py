print("Welcome to Treasure Island")
print("Your mission is to find the treasure")

choice_one = input("You reach a path.  Will you go left or right: ").lower()

if choice_one == "left":
    choice_two = input("You find youself at a lake.  Will you jump in and swim for it or will you wait?: ").lower()

    if choice_two == "wait":
        choice_three = input("You are confronted with three doors.  One Red, one yellow, and one blue.  Pick one to open: ").lower()
    
        if choice_three == "yellow":
            print("You win!")
        elif choice_three == "red":
            print("You step into a blazing inferno. Game over")
        elif choice_three == "blue":
            print("You enter a room of beasts. Game over")
        else:
            print("Out of bounds. Game over")

    else:
            print("You got eaten by a kraken. Game over")

else:
    print("Fall into a hole. Game over.")

    

