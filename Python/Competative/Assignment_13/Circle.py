########################################################
#
#   Accept radius of circle and print area of circle
#
########################################################

def AreaofCircle(R,PI=3.14):
    return PI * R * R

def main():
    Value = int(input("Enter the radius : "))

    Result = AreaofCircle(Value)

    print("Area of Circle is ",Result)

if __name__ == "__main__":
    main()
