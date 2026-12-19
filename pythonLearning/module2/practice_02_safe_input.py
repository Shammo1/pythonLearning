def get_positive_start():
    while True:
        answer = input("Enter a positive whole number: ").strip()
        try:
            number = int(answer)
        except ValueError:
            print("Try again")
            continue

        if number <= 0:
            print("Not a positive number")
            continue
        else:
            return number


if __name__ == "__main__":
    start = get_positive_start()
    print(f"Accepted: {start}")
