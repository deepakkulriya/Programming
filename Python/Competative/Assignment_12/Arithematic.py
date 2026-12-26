########################################################
#
#   Accept two numbers and print addition,substraction,
#   multiplication and division
#
########################################################

Additon = lambda A,B : A + B
Substraction = lambda A,B : A - B
Multiplication = lambda A,B : A * B
Division = lambda A,B : A / B

def main():
    Value1 = int(input("Enter the first number :"))
    Value2 = int(input("Enter the second number :"))

    AResult = Additon(Value1,Value2)
    print("Addition is ",AResult)
    
    SResult = Substraction(Value1,Value2)
    print("Substraction is ",SResult)

    MResult = Multiplication(Value1,Value2)
    print("Multiplication is ",MResult)

    DResult = Division(Value1,Value2)
    print("Division is ",DResult)
    
if __name__ == "__main__":
    main()
