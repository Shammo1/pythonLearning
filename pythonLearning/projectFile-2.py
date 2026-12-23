from datetime import datetime
##
def showNotes(filename):
    create = f"{filename}.txt"
    try:
        f = open(create, "r")
        data = f.read()
        f.close()
        if not data.strip():
            print("File is empty")
        else:
            print(data)
    except FileNotFoundError:
        print("File not found")

def addNotes():
    choice = input("1.Create new file\n2.Edit existing file\n")
    fileName=input("Enter File name\n")
    create = f"{fileName}.txt"
    if choice == "1":
        try:
            f = open(create, "x")  
            
            note = input("whats new today?\n")
            now = datetime.now().strftime("%Y-%m-%d %H:%M")
            f.write(f"[{now}] {note}\n")
            f.close()
            print("saved")
        except FileExistsError:
            print("File already exists, choose edit")

    elif choice == "2":
        try:
            f = open(create, "r")
            lines = f.readlines()
            f.close()
        except FileNotFoundError:
            print("File not found, choose create")
            return

        number = 1
        for line in lines:
            print(number, line.strip())
            number += 1

        line_no = int(input("Which line to edit?\n"))
        if 1 <= line_no <= len(lines):
            lines[line_no - 1] = input("Write the new note\n") + "\n"
            f = open(create, "w")
            f.writelines(lines)
            f.close()
            print("updated")
        else:
            print("Wrong line number")

    else:
        print("Wrong choice")
        
        
while(True):
    option=int(input("1.Add Notes\n2.Show Notes\n3.Exit\n"))
    if option == 1:
        addNotes()
    elif option==2:
        user_file = input("File name?\n")
        showNotes(user_file)
    elif option ==3:
        print("Good Bye")
        break
    else:
        print("Wrong Choice")
        
