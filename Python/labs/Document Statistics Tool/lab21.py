print("========================================================")
print("               DOCUMENT STATISTICS ANALYZER             ")
print("========================================================")

def get_document_statistic(filename):
    with open(filename,"r") as f:
        content= f.readlines()
    line_count= len(content)
    word_count=0
    char_count=0
    for line in content:
        words=line.split()
        word_count+=len(words)
        char_count+=len(line)
    return line_count,word_count,char_count
def display_document(filename):
    with open(filename,"r") as f:
        lines= f.readlines()
    for i , line in enumerate(lines,start=1):
        print(i,"|",line,end="")
while True:
    print("\n Select an operation:")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")
    choice=input("Enter choice(1-3):")
    if choice=="1":
        filename = "document.txt"
        line_count,word_count,char_count = get_document_statistic(filename)
        print("\n=========DOCUMENT REPORT =========")
        print("Target File:",filename)
        print("Total Lines:", line_count)
        print("Total Word:", word_count)
        print("Total Char:",char_count)
        print("===================================")
    elif choice =="2":
        print("\n--------DOCUMENT CONTENT--------")
        display_document("document.txt")
    elif choice=="3":
        print("Thank you for using Document Statistics Analyzer. Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")