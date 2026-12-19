# Unit 2 - Q2.3

import math

history = []

while True:
    print("\n1.Add 2.Subtract 3.Multiply")
    print("4.Divide 5.Power 6.Square Root")
    print("7.Log 8.Sin 9.Cos 10.History 11.Exit")

    try:
        ch = int(input("Enter choice: "))

        if ch == 11:
            break

        if ch == 10:
            print(history)
            continue

        a = float(input("Enter first number: "))

        if ch in [6, 7, 8, 9]:
            b = None
        else:
            b = float(input("Enter second number: "))

        if ch == 1:
            result = a + b
        elif ch == 2:
            result = a - b
        elif ch == 3:
            result = a * b
        elif ch == 4:
            result = a / b
        elif ch == 5:
            result = a ** b
        elif ch == 6:
            if a < 0:
                raise ValueError("Negative square root")
            result = math.sqrt(a)
        elif ch == 7:
            result = math.log(a)
        elif ch == 8:
            result = math.sin(math.radians(a))
        elif ch == 9:
            result = math.cos(math.radians(a))
        else:
            print("Invalid choice")
            continue

        print("Result:", result)
        history.append(result)

    except ZeroDivisionError:
        print("Cannot divide by zero")
    except ValueError as e:
        print("Invalid input:", e)
    except OverflowError:
        print("Number too large")
    except Exception as e:
        print("Error:", e)
    else:
        print("Calculation successful")
    finally:
        print("Calculator operation completed")
