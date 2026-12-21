def main():
    student = {
        "name": "saam",
        "age": 20,
        "height": 5.7,
    }

    print(student["name"])
    student["age"] = 22
    student["course"] = "python"
    if "course" in student:
        print("yes")

    student.pop("height")
    print(student)

    for key, value in student.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
