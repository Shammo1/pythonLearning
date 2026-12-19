def calculate_total(base_price, tax_rate=0.05, *adjustments):
    adjusted_price = base_price
    for adjustment in adjustments:
        adjusted_price += adjustment

    tax = adjusted_price * tax_rate
    result = tax + adjusted_price
    return round(result, 2)


def main():
    print(calculate_total(100))
    print(calculate_total(100, 0.10))
    print(calculate_total(100, 0.05, 10, -5))


if __name__ == "__main__":
    main()
