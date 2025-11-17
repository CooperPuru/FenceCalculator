def int_check(question):
    error = "Please enter a number that is more than zero and is not a half number.\n"
    while True:

        try:
            # ask the user for a number
            response = int(input(question))

            # check that the number is more than zero
            if response > 0:
                return response
            else:
                print(error)

        except ValueError:
            print(error)

def float_check(question):
    error = "Please enter a number that is more than zero.\n"
    while True:

        try:
            # ask the user for a number
            response = float(input(question))

            # check that the number is more than zero
            if response > 0:
                return response
            else:
                print(error)

        except ValueError:
            print(error)

keep_going = ""
while keep_going == "":
    width = int_check("Width (metres): ")
    height = int_check("Height (metres): ")
    cost = float_check("Cost per metre: $")

    perimeter = 2 * (width + height)
    price = perimeter * cost

    print()
    print(f"Perimeter: {perimeter}m")
    print(f"Price: ${price:.2f}")

    keep_going = input("Press enter to keep going or any key to quit.")
    print()

print("Thank you for using the fencing calculator")
