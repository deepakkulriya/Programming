#######################################################
#
#   Write a lambda function using filter() which 
#   accepts a list of numbers and returns the count
#   of even numbers
#
#######################################################

CountEven = lambda A : A % 2 == 0  

def main():
    Value = []
    
    Size = int(input("Enter the number of elements :"))

    for i in range(Size):
        i = int(input())
        Value.append(i)

    Result = list(filter(CountEven,Value))

    print("Count of even numbers are : ",len(Result))

if __name__ == "__main__":
    main()