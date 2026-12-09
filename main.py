#Group 16
# Michael Sena
# Andrew Arroyos
# Lab Assignemnt 14 - In this program we're going to create a puppy simulator program where we can feed or play with the puppy. 
# Puppy reacts differently to functions depending which of the three states it's in, which is asleep/eating/playing.

import check_input
from puppy import Puppy


def main():
    """
    Run the puppy simulator until the user chooses to quit
    """
    # create the Puppy object
    puppy = Puppy()
    print("Congratulations on your new puppy!")

    choice = 0

    # repeat the menu until the user chooses to quit
    while choice != 3:

        # display the menu options
        print("What would you like to do?")
        print("1. Feed the puppy")
        print("2. Play with the puppy")
        print("3. Quit")

        choice = check_input.get_int_range("Enter choice: ", 1, 3)

        # feed the puppy and display its reaction
        if choice == 1:
            print("\n" + puppy.give_food())

        # play with the puppy and display its reaction
        elif choice == 2:
            print("\n" + puppy.throw_ball())


main()