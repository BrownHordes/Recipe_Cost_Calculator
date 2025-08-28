def make_statement(statement, decoration):
    print(f"{decoration * 2}  {statement}  {decoration * 3}")


def yes_no(question):
    """Checks that the users enter yes / y or no / n to a question"""
        # print(make_statement("Recipe Cost", "🍳"))

    while True:
        response = input(question).lower()

        if response == "yes" or response == "y":
            return "yes"
        elif response == "no" or response == "n":
            return "no"
        else:
            print("Please enter yes (y) or no (n).\n")


def instructions():
        make_statement("Instructions", "-")

        print("""In this program it will tell you you how much money you need for food
        and all the weights you need for the meal you are making. """)

want_instructions = yes_no("Do you want to see the instructions? ")

if want_instructions == "yes":
    instructions()
