def main() :
    Data = list()
    Size = int(input("Enter the number of elemets : "))
    print("Enter the elements : ")

    for i in range(Size) :
        no = int(input())
        Data.append(no)

    print("The list of numbers is :", Data)

    FData = list(filter(lambda No : (No % 3 == 0) and (No % 5 == 0), Data))
    print("The list of numbers divisible by 3 and 5 is :", FData)

if __name__ == "__main__" :
    main()