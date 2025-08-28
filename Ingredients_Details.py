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




def Units_goal(Ingredient_name):
        while True:
            unit = input(f"What are the units for {Ingredient_name} (kg/g): ")
            if unit in ["kg", "g"]:
                break
            print("Please enter either kg or g.")

        weight = num_check(f"Weight of {Ingredient_name} in {unit}: ")

        if unit == "kg":
            weight *= 1000

        return weight


print(f"Type 'xxx' to continue")

while True:


    ingredient_name = not_blank("Name Of Ingredient: ")

    if ingredient_name == "xxx":
        break

    total_grams = Units_goal(ingredient_name)
    print(f"Total weight of {ingredient_name} is {total_grams} grams.")


    cost = num_check("Price For Amount Used: ", "Float")
