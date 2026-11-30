filename = "report.txt"
sample_text ="""Annual Technology and AI Progress Report.
The adoption of Artificial Intelligence accelerated across business units.
AI algorithms improved diagnostic accuracy in healthcare operations.
Data engineering pipelines were upgraded to support real-time data streaming.
The company plans further investments in AI research and machine learning."""
with open(filename,"w") as file:
    file.write(sample_text)
def search_keyword(filename,keyword):
    count = 0
    with open(filename,"r") as file:
        for line_no, line in enumerate(file,start=1):
            matches = line.lower().count(keyword.lower())
            if matches > 0 :
                count += matches
                print("Line", line_no,
                      "(", matches, "match):",line.strip())
        print("[FOUND] Total occurrences of",
              keyword,":", count)
def display_document(filename):
    with open(filename, "r") as f:
        print("---Full Report Document(report.txt)---")
        for line_no, line in enumerate(f,start = 1):
            print(line_no, "|", line.strip())
print("==========================================")
print("          KEYWORD SEARCH UTILITY          ")
print("==========================================")
while True:
    print("Select an operation:")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")
    choice = input("Enter choice(1-3):")
    if choice =="1":
        keyword = input("Enter keyword to search:")
        search_keyword(filename, keyword)
    elif choice == "2":
        display_document(filename)
    elif choice == "3":
        print("Thank you for using keyword Search Utility. Goodbye!")
        break
    else:
        print("[ERROR] Invalid choice.Please try again.")