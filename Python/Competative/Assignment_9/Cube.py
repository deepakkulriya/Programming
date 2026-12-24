########################################################
#
#   Accept one numbers and print cube of that number
#
############################################################

def Cube(No):
    return No * No * No

def main():
    Value = int(input("Enter the number : "))
    Result = Cube(Value)
    print("The Cube of ",Value," is ",Result)

if __name__ == "__main__":
    main()

    