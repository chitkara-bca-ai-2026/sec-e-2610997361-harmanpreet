import os 
filename = "student_marks.txt"
if not os.path.exists(filename):
    with open(filename, "w") as f:
        f.write("Aman,    85\n")
        f.write("Riya,    92\n")
        f.write("Karan,  78\n")
def store_student(filename, name, marks):
    with open(filename, "a")  as f:
        f.write(f"{name},{marks}\n")
    print("[SUCCESS] Record for" , name,
          "(",marks, "marks) stored successfully.")
def display_and_calculate_average(filename):
    if os.path.exists(filename):
        with open(filename,"r") as f:
            lines = f.readlines()
        total_marks = 0
        marks_list = []
        print("===========STUDENT MARKS LEDGER===========")
        print("No.  Student Name           Marks Obtained")    
        print("------------------------------------------")
        for i, line in enumerate(lines,start=1):
            name, marks = line.strip().split(",")
            marks = int(marks)
            marks_list.append(marks)
            print(i,"    ", name, "                    ", marks)
        if len(marks_list)> 0 :
            total_marks = sum(marks_list)
            average = total_marks / len(marks_list)
            print("------------------------------------------")
            print("Total Students:", len(marks_list))
            print("Total Marks   :", total_marks)
            print(f"Class Averge  : {average:.2f}")
        else:
            print("No student records found.")
    else:
        print("[ERROR] File does not exist.")
print("==================================================")
print("       STUDENT MARKS FILE HANDLING TOOL           ")
print("==================================================")
while True:
    print("Select an operation:")
    print("1. Display Records & Class Average")
    print("2. Add & Store Student Marks")
    print("3. Exit")
    choice = input("Enter choice(1-3):")
    if choice == "1":
        display_and_calculate_average(filename)
    elif  choice == "2":
        name = input("Enter student Name:")
        marks = int(input("Enter Marks(0-100):"))
        if 0 <= marks <= 100:
            store_student(filename, name, marks)
        else:
            print("[ERROR] Marks must be between 0 and 100.")
    elif choice =="3":
        print("Thank you for using Student Marks Tool. Goodbye!")  
        break
    else:
        print("[ERROR] Invalid choice. Please try again.")