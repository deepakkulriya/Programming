#######################################################################
#
#   Write a program which accept one number and display below pattern.
#   Input : 5
#   Output: *   *   *   *   *
#           *   *   *   *   *
#           *   *   *   *   *
#           *   *   *   *   *
#           *   *   *   *   *
#######################################################################

import Arithmetic as Ar

def Pattern(No):

    for i in range(No):
        for j in range(No):
            print("*",end="  ")
        print()


def main():
    Value = int(input("Enter the number :"))

    Pattern(Value)

if __name__ == "__main__":
    main()