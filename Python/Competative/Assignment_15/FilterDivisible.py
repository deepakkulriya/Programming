#######################################################
#
#   Write a lambda function using filter() which 
#   accepts a list of numbers and returns a list of 
#   numbers divisible by both 3 and 5
#
#######################################################

Divisible = lambda A : A % 3 == 0 and A % 5 == 0

def main():
    Value = []

    Size = int(input("Enter the number of elements :"))

    print("Enter the elements:")
    for i in range(Size):
        i = int(input())
        Value.append(i)
    
    Result = list(filter(Divisible,Value))

    print(Result)

if __name__ == "__main__":
    main()