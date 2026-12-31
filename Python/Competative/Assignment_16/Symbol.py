#######################################################################
#
#   Write a program which accept number from user and print that 
#   number of "*" on screen.
#
#######################################################################

def main():
    Value = int(input("Enter the number :"))

    for i in range(Value):
        print("*",end="  ")


if __name__ == "__main__":
    main()