import pandas

def make_statement(statement, decoration):
    print(f"{decoration * 2}  {statement}  {decoration * 3}")


def not_blank(question):
    """Checks that a user response is not blank"""

    while True:
        response = input(question)

        if response != "":
            return response

        print("Sorry, this cant be blank. Please try again.\n")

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


print(f"Type 'xxx' to continue")

while True:


    ingredient_name = not_blank("\nName Of Ingredient: ")

    if ingredient_name == "xxx":
        break

    amount = num_check(f"How Much Grams Used: ")

    amount_bought = num_check(f"How Much Grams Bought From The Store: ")

    cost = num_check("Price For Amount Bought: ", "Float")

    cost_to_make = cost/amount_bought * amount
    cost_to_make = make_statement(f"Price For {ingredient_name} Is {cost_to_make}", "💰")




