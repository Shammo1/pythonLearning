def main():
    inventory = {
        "apples": {"price": 1.50, "stock": 10},
        "bread": {"price": 2.00, "stock": 5},
    }

    inventory["milk"] = {"price": 1.25, "stock": 8}
    inventory["apples"]["stock"] = 12

    print(inventory.get("oranges", "Not in inventory"))

    for product_name, details in inventory.items():
        print(
            f"{product_name}: price={details['price']}, "
            f"stock={details['stock']}"
        )

    in_stock = {
        product_name: details["stock"]
        for product_name, details in inventory.items()
        if details["stock"] > 0
    }
    print(in_stock)


if __name__ == "__main__":
    main()
