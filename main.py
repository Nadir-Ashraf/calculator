def add(*args):  # *args store values in a tuple. eg: (10, 20, 30)
    result = 0
    for (
        number
    ) in (
        args
    ):  # used "in" instead of range(), because "in" directly gives each value from "args tuple"
        result += number
    return result


def subtract(*args):
    for i in range(len(args) - 1):
        if i == 0:
            result = args[i] - args[i + 1]
        else:
            result = result - args[i + 1]
    return result


def multiply(*args):
    for i in range(len(args) - 1):
        if i == 0:
            result = args[i] * args[i + 1]
        else:
            result = result * args[i + 1]
    return result


def divide(*args):
    for i in range(len(args) - 1):
        if i == 0:
            result = args[i] / args[i + 1]
        else:
            result = result / args[i + 1]
    return result


# Starting point
while True:
    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = int(input("\nEnter your choice: "))

    match choice:
        case 1:
            numbers = list(
                map(int, input("Enter numbers: ").split())
            )  # take num as string, then convert to int using map() then convert to list
            result = add(
                *numbers
            )  # unpack numbers list using *. eg: [10, 20, 30] -> 10, 20, 30
            print("Result: ", result)
        case 2:
            numbers = list(map(int, input("Enter numbers: ").split()))
            result = subtract(*numbers)
            print("Result: ", result)
        case 3:
            numbers = list(map(int, input("Enter numbers: ").split()))
            result = multiply(*numbers)
            print("Result: ", result)
        case 4:
            numbers = list(map(int, input("Enter numbers: ").split()))
            result = divide(*numbers)
            print("Result: ", result)
        case 5:
            print("Exiting...")
            break
        case _:
            print("Invalid choice")
