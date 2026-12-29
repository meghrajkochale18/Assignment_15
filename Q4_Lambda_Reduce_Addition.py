from functools import reduce

def main() :
    Data = list()
    Size = int(input("Enter the number of elements : "))
    print("Enter the elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    print("The list of numbers is :", Data)

    RData = reduce(lambda No1, No2 : No1 + No2, Data)
    print("Adition of numbers is :", RData)

if __name__ == '__main__' :
    main()