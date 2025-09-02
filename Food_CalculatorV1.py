# Pandas goes here
import pandas
from pandas.core.interchange.dataframe_protocol import DataFrame


def make_statement(statement, decoration):
    print(f"{decoration * 2}  {statement}  {decoration * 3}")

# checks if the user selected yes or no

def yes_no(question):
    """Checks that the users enter yes / y or no / n to a question"""
    print("    🍳🍳🍳 Recipe Cost 🍳🍳🍳\n")

    while True:
        response = input(question).lower()

        if response == "yes" or response == "y":
            return "yes"
        elif response == "no" or response == "n":
            return "no"
        else:
            print("Please enter yes (y) or no (n).\n")

# Instructions code here

def instructions():
    make_statement("Instructions", "-")

    print("""In this program it will tell you you how much money you need for food
        and all the weights you need for the meal you are making. """)


want_instructions = yes_no("Do you want to see the instructions? ")

if want_instructions == "yes":
    instructions()

# Makes sure the answer is not left blank

def not_blank(question):
    """Checks that a user response is not blank"""

    while True:
        response = input(question)

        if response != "":
            return response

        print("Sorry, this cant be blank. Please try again.\n")

# The number checker goes here

def num_check(question, num_type="float", exit_code=None):
    """Checks that response is a float / integer more than zero"""

    error = "Please enter a number more than zero."

    while True:
        response = input(question)

        if response == exit_code:
            return response

        try:
            if num_type == "float":
                response = float(response)
            else:
                response = float(response)

            if response > 0:
                return response
            else:
                print(error)

        except ValueError:
            print(error)

# String checker makes sure they select a word from the list

def string_check(question, valid_ans_list, num_letters=1):
    """"Checks that users enter the full word
    or the latter/s of a word from a list of valid responses"""

    while True:

        response = input(question).lower()

        for item in valid_ans_list:

            if response == item:
                return item

            elif response == item[:num_letters]:
                return item

# Panda names go here

all_ingredient_name = []
all_amount = []
all_amount_bought = []
all_cost = []
all_cost_to_make = []

food_calculator = {
    'Name': all_ingredient_name,
    'Amount Used': all_amount,
    'Bought Amount': all_amount_bought,
    'Cost': all_cost,
    'How Much Cost': all_cost_to_make
}

# Asks the user the serving size

print()

name = not_blank("Name Of Recipe: ")

number_servings = num_check("Number Of Servings: ")

print(f"\nYou are making {number_servings} servings of {name}")

# Main code goes here

while True:

    print(f"Type 'xxx' to continue")

    ingredient_name = not_blank("\nName Of Ingredient: ")

    if ingredient_name == "xxx":
        break

# Print statements and questions go here

    amount = num_check(f"How Much Grams Used: ")
    amount_bought = num_check(f"How Much Grams Bought From The Store: ")
    cost = num_check("Price For Amount Bought: ", "Float")
    cost_to_make = cost / amount_bought * amount

    make_statement(f"Price For {ingredient_name} Is {cost_to_make}", "💰")

# Pandas appends go here

    all_ingredient_name.append(ingredient_name)
    all_amount.append(amount)
    all_amount_bought.append(amount_bought)
    all_cost.append(cost)
    all_cost_to_make.append(cost_to_make)

# Dataframe goes here and the questions go here

food_calculator_frame: DataFrame = pandas.DataFrame(food_calculator)

cost_to_make = food_calculator_frame['How Much Cost'].sum()

total_price = cost_to_make / number_servings

total_price_string = f"Total Price: ${total_price:.2f} Per Serving"

heading_string = "\n=== Food Calculator ===\n"

to_write = [heading_string ,
            food_calculator_frame,
            total_price_string]

for item in to_write:
    print(item)
