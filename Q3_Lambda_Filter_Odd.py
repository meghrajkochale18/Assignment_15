def main() :
    Data = list()
    Size = int(input("Enter the number of elements : "))
    print("Enter the elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    print("The list of numbers is :", Data)

    FData = list(filter(lambda No : No % 2 != 0, Data))
    print("Odd numbers are :", FData)

if __name__ == '__main__' :
    main()  