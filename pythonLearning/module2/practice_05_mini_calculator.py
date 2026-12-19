from practice_04_safe_division import get_number


def main():
    while True:
        operation = input("Choose +, -, *, /, or q to quit: ").strip()

        if operation == "q":
            print("Goodbye!")
            break

        if operation not in ("+", "-", "*", "/"):
            print("Unsupported operation.")
            continue

        first = get_number("First number: ")
        second = get_number("Second number: ")

        if operation == "+":
            result = first + second
        elif operation == "-":
            result = first - second
        elif operation == "*":
            result = first * second
        else:
            try:
                result = first / second
            except ZeroDivisionError:
                print("Cannot divide by zero.")
                continue
        print(result)

if __name__ == "__main__":
    main()
