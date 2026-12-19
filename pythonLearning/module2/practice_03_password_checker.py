PRACTICE_PASSCODE = "4821"


def is_valid_passcode(passcode):
    return (
        len(passcode) == 4
        and passcode.isdigit()
        and passcode == PRACTICE_PASSCODE
    )


if __name__ == "__main__":
    passcode = input("Enter the 4-digit practice passcode: ").strip()

    if is_valid_passcode(passcode):
        print("Passcode matches.")
    elif len(passcode) != 4 or not passcode.isdigit():
        print("Passcode must contain exactly four digits.")
    else:
        print("Passcode does not match.")
