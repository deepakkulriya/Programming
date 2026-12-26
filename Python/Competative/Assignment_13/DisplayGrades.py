########################################################
#
#   Accept marks and display grade 
#   Condition:
#   - >= 75 -> Distinction
#   - >= 60 -> First Class
#   - >= 50 -> Second Class
#   - < 50  -> Fail
#
########################################################

def Grades(No):

    if No >= 75:
        print("You PASS with Distinction")
    elif No >= 60:
        print("You PASS with First Class")
    elif No >= 50:
        print("You PASS with Second Class")
    else:
        print("You Fail ")

def main():
    Value = int(input("Enter the Marks : "))

    Grades(Value)

if __name__ == "__main__":
    main()
