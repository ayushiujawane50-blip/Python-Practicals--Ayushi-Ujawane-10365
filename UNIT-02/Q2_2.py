# Unit 2 - Q2.2

count = 0

def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

def list_sum(a):
    if len(a) == 0:
        return 0
    return a[0] + list_sum(a[1:])

def binary_search(a, key):
    if len(a) == 0:
        return False
    mid = len(a)//2
    if a[mid] == key:
        return True
    if key < a[mid]:
        return binary_search(a[:mid], key)
    return binary_search(a[mid+1:], key)

while True:
    print("\n1.Factorial 2.Fibonacci 3.List Sum")
    print("4.Binary Search 5.Data Pipeline 6.Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))

    elif ch == 2:
        n = int(input("Enter number: "))
        for i in range(n):
            print(fibonacci(i), end=" ")

    elif ch == 3:
        a = list(map(int, input("Enter numbers: ").split()))
        print("Sum:", list_sum(a))

    elif ch == 4:
        a = sorted(list(map(int, input("Enter sorted numbers: ").split())))
        key = int(input("Enter search value: "))
        print("Found:", binary_search(a, key))

    elif ch == 5:
        a = list(map(int, input("Enter numbers: ").split()))
        clean = list(filter(lambda x: x >= 0, a))
        even = list(filter(lambda x: x % 2 == 0, clean))
        square = list(map(lambda x: x*x, even))
        discount = list(map(lambda x: x*0.9, even))

        print("Clean:", clean)
        print("Even:", even)
        print("Squares:", square)
        print("After 10% discount:", discount)

    elif ch == 6:
        break

    else:
        print("Invalid choice")
