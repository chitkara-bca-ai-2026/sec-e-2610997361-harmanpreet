import csv 
def write_student(filename):
   with open(filename,"w",newline="") as f:
      writer = csv.writer(f)
      writer.writerow(["RollNo","Name","Subject","Marks"])
      writer.writerow([
          [101,"Aman","Python",85],
          [102,"Riya","Python",92],
          [103,"Karan","Python",45],
          [104,"neha","Python",78],
          [105,"Rohit","Python",38],
          [106,"Pooja","Python", 62]
])
print("CSV file created successfully!")
def read_all_students(filename):
    with open(filename,"r") as f:
        reader = csv.DictReader(f)
        print("=========== ALL ENROLLED STUDENTS ============")
        print("Roll No.   Name        Subject        Marks")
        print("---------------------------------------------")
        count = 0
        for row in reader:
            print(f"{row['RollNo']:<11}{row['Name']:<11}{row['Subject']:<13}{row['Marks']}")
            count+= 1
            print("---------------------------------------------")
            print("Total Records:", count)
def filter_students_above_threshold(filename, threshold=50):
    with open(filename,"r") as f:
        reader = csv.DictReader(f)
        print(f"=============STUDENTS WITH MARKS> {threshold}==================")
        print("Roll No.   Name        Subject        Marks")
        print("---------------------------------------------------------------")
        count = 0
        for row in reader:
            if int(row['Marks']) >threshold:
                print(f"{row['Rollno']:<11}{row['Name']:<11}{row['Subject']:<13}{row['Marks']}")
                count += 1
                print("---------------------------------------------------------------")
                print("Qualified Students Count:",count)
filename = "students_data.csv"
write_student(filename)
read_all_students(filename)
filter_students_above_threshold(filename,50)
while True :
    print("================STUDENT RESULT ANALYSIS  SYSTEM =================")
    print("1. Display All Students from CSV")
    print("2. Filter Students from CSV")
    print("3. Exit")
    choice = input("Enter choice(1-3):")
    if choice == "1":
        read_all_students(filename)
    elif choice == "2":
        filter_students_above_threshold(filename,50)
    elif choice == "3":
        print("Thank you for using Student Result Analysis System. Goodbye!")
        break
    else:
        print("Invalid choice! Please enter 1,2 or 3.")