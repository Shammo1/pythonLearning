def countdown(start):
    while start > 0:
        print(start)
        start = start - 1
    print("Go!")


if __name__ == "__main__":
    countdown(5)
