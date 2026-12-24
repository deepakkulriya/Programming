########################################################
#
#   Accept one numbers and print square of that number
#
############################################################

def Square(No):
    return No * No

def main():
    Value = int(input("Enter the number : "))
    Result = Square(Value)
    print("The square of ",Value," is ",Result)

if __name__ == "__main__":
    main()

    