students=[]
print("1.Add student")
print("2.View student")
print("3.search student")
print("4.delete student")
print("5.count students")
print("6.Exit")
while True:
    try:
        choice=int(input("enter ur choice:"))
        if choice==1:
            name=input("enter student name:")
            students.append(name)
            print("studented added")
        elif choice==2:
            if len(students)==0:
                print("no students found")
            else:
                for student in students:
                    print(student)
        elif choice==3:
            name=input("enter student name: ")
            if name in students:
                print("student found")
            else:
                print("not found")
        elif choice==4:
            name=input("enter student name")
            if name in students:
                students.remove(name)
                print(name ,"deleted")
            else:
                print("not found") 
        elif choice==5:
            print("students count",len(students))
        elif choice==6:
            print("exiting...")
            break
        else:
            print("invalid choice")
    except ValueError:
        print("enter only the numbers")

       
