def get_number(prompt):
    while True:
        answer = input(prompt).strip()
        try:
            number = float(answer)
        except ValueError:
            print("Please enter a valid number.")
            continue
        return number


def main():
    first = get_number("First number: ")
    second = get_number("Second number: ")

    try:
        result = first / second
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    else:
        print(result)


if __name__ == "__main__":
    main()
# ============ Python Common Exceptions ============

# ValueError         -> value er type thik, kintu mane thik na
#                       int("abc")
# ZeroDivisionError  -> 0 diye bhag kora
#                       5 / 0
# TypeError          -> vul type er shathe kaj kora
#                       "5" + 3
# IndexError         -> list er baire index access kora
#                       [1, 2][5]
# KeyError           -> dictionary te nai emon key
#                       d["x"]
# FileNotFoundError  -> file khuje pay na
#                       open("nai.txt")
# json.JSONDecodeError -> bhalo na emon JSON porte gele
#                       json.loads("abc")
# AttributeError     -> object e nai emon attribute/method
#                       "abc".foo()
# NameError          -> variable age define kora hoyni
#                       print(xyz)
# ImportError        -> module import kora jay na
#                       import nai_module
# IndentationError   -> indentation (space) vul
# SyntaxError        -> syntax vul (jemon colon `:` bhule jaowa)

# ============ Family (hierarchy) ============
# Exception
# |-- ValueError
# |     |-- json.JSONDecodeError
# |-- ArithmeticError
# |     |-- ZeroDivisionError
# |-- LookupError
# |     |-- IndexError
# |     |-- KeyError
# |-- OSError
# |     |-- FileNotFoundError
# |-- TypeError

# ============ try / except pattern ============
# try:
#     ...            # je code e error hote pare
# except ValueError:
#     ...            # error hole eta chole
# else:
#     ...            # error NA hole shudhu eta chole
# finally:
#     ...            # error hok ba na hok, shob shomoy chole

# ============ Nijer exception banano ============
class TaskError(Exception):
    pass

# raise TaskError("Task not found")

# ============ Mone rakhar rule ============
# 1. Specific exception dhoro (ValueError), `except:` likho na.
# 2. while True thakle return ba break lagbe.
# 3. except e continue dile loop abar shuru hoy.