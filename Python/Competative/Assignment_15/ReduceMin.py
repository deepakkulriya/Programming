#######################################################
#
#   Write a lambda function using reduce() which 
#   accepts a list of numbers and returns the minimum
#   element
#
#######################################################

from functools import reduce

Minimum = lambda A,B : A if A < B else B

def main():
    Value = []

    Size = int(input("Enter the number of elements :"))

    print("Enter the elements:")
    for i in range(Size):
        i = int(input())
        Value.append(i)
    
    Result = reduce(Minimum,Value)

    print("Minimum element is : ",Result)

if __name__ == "__main__":
    main()