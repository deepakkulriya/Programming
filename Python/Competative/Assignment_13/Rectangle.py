########################################################
#
#   Accept length and width of rectangle and prints 
#   area
#
########################################################

def AreaofRectangle(No1,No2):
    return No1 * No2

def main():
    Value1 = int(input("Enter the length : "))
    Value2 = int(input("Enter the width : "))

    Result = AreaofRectangle(Value1,Value2)

    print("Area of Rectangle is ",Result)

if __name__ == "__main__":
    main()
