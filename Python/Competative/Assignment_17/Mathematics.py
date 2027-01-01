#######################################################################
#
#   This file uses arithmetic module for calculations
#
#######################################################################

from Arithmetic import *

def main():
    Value1 = int(input("Enter first number :"))
    Value2 = int(input("Enter second number :"))

    Ans = Add(Value1,Value2)
    print("Addition is :",Ans)

    Ans = Sub(Value1,Value2)
    print("Substraction is :",Ans)

    Ans = Mult(Value1,Value2)
    print("Multiplication is :",Ans)
    
    Ans = Div(Value1,Value2)
    print("Division is :",Ans)

if __name__ == "__main__":
    main()