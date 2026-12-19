# Unit 3 - Q3.1

class BankAccount:
    count = 0
    interest_rate = 5

    def __init__(self, acc_no, balance):
        self._acc_no = acc_no
        self.__balance = balance
        self.history = []
        BankAccount.count += 1

    @staticmethod
    def validate(acc_no):
        return len(str(acc_no)) >= 5

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited " + str(amount))
            print("Deposit successful")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawn " + str(amount))
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

    def transfer(self, other, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transfer " + str(amount))
            other.history.append("Received " + str(amount))
            print("Transfer successful")
        else:
            print("Transfer failed")

    def show(self):
        print("Account:", self._acc_no)
        print("Balance:", self.__balance)
        print("History:", self.history)

    @classmethod
    def update_rate(cls, rate):
        cls.interest_rate = rate


accounts = {}

while True:
    print("\n1.Create 2.Deposit 3.Withdraw")
    print("4.Transfer 5.Display 6.Update Interest 7.Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        acc = input("Account number: ")
        if BankAccount.validate(acc):
            accounts[acc] = BankAccount(acc, float(input("Initial balance: ")))
            print("Account created")
        else:
            print("Invalid account number")

    elif ch in [2, 3, 4, 5]:
        acc = input("Enter account number: ")

        if acc not in accounts:
            print("Account not found")
            continue

        obj = accounts[acc]

        if ch == 2:
            obj.deposit(float(input("Amount: ")))
        elif ch == 3:
            obj.withdraw(float(input("Amount: ")))
        elif ch == 4:
            other = input("Receiver account: ")
            if other in accounts:
                obj.transfer(accounts[other], float(input("Amount: ")))
            else:
                print("Receiver not found")
        else:
            obj.show()

    elif ch == 6:
        BankAccount.update_rate(float(input("New interest rate: ")))
        print("Rate updated")

    elif ch == 7:
        break

    else:
        print("Invalid choice")

print("Total accounts:", BankAccount.count)
