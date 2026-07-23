from functional_utils import FilterX, MapX, ReduceX                #import required Modules

ChkEven = lambda no : (no%2 == 0)

Square = lambda no : no*no

Summation = lambda no1,no2 : no1+no2


def main():
    print("-"*60)                   #main function
    print("User-Defined Filter, Map and Reduce Functions Demonstration")
    print("-"*60)

    numbers = list()
    item = int(input(f"Enter the number of elements to be enter in the list :"))

    for i in range(item):
        values = int(input(f"Enter Element {i+1} : "))             #Function for accepting user input in a list
        numbers.append(values)

    print(f"Input Data is : {numbers}")

    filtered = FilterX(ChkEven,numbers)
    print(f"Result after the Filter Function : {filtered}")

    if filtered is None:
        print(f"Filter failed")
        return
    
    mapped = MapX(Square,filtered)
    print(f"Result after Map Function : {mapped}")

    if mapped is None:
        print("Map failed")
        return
    
    reduced = ReduceX(Summation,mapped)
    print(f"Result aftre Reduce Function : {reduced}")

    print("-"*65)
    print("Thank You for Using User-Defined Filter, Map and Reduce Functions")
    print("-"*65)

if __name__ == "__main__":          #Start Function
    main()