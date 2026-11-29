from abc import ABC, abstractmethod

class LowBalanceError(Exception):
    pass

class Account(ABC):
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance          # private

    @abstractmethod
    def account_type(self):
        pass

    def get_balance(self):
        return self.__balance

    def __str__(self):
        return f"Name: {self.name}, Type: {self.account_type()}, Balance: {self.get_balance()}"

    def __add__(self, other):
        return self.get_balance() + other.get_balance()

    def deposit(self , amount):
        if amount<=0:
            raise ValueError("Amount is Greater Than Zero")
        self.__balance += amount
    def withdraw(self , amount):
        if amount > self.__balance:
            raise LowBalanceError("Balance Is low!")
        self.__balance -= amount

    def save_record(self , text):
        with open("Week_02/accounts.txt" , "a") as f:
            f.write(text + "\n")   

class SavingAccount(Account):
    def account_type(self):
        return "Saving"


class CurrentAccount(Account):
    def account_type(self):
        return "Current"

ali = SavingAccount("Ali", 5000)
sara = CurrentAccount("Sara", 3000)

ali.save_record(str((ali)))
sara.save_record(str((sara)))

#Ali
try:
    ali.deposit(1000)
except ValueError as e:
    print(e) 
    ali.save_record(f"Error (Ali): {e}")

except Exception as e:
    print(e)       
finally:
    print("Transaction End!")

# try:
#     ali.withdraw(7000)
# except LowBalanceError as e :
#     print(e)
#     ali.save_record(f"Error (Ali): {e}")
# except Exception as e:
#     print(e)
# finally:
#     print("Transaction End!")

#Sara
# try:
#     sara.deposit(5000)
# except ValueError as e:
#     print(e)
#     sara.save_record(f"Error (Sara): {e}") 
# except Exception as e:
#     print(e)       
# finally:
#     print("Transaction End!")

   
try:
    sara.withdraw(2000)
except LowBalanceError as e :
    print(e)
    sara.save_record(f"Error (Sara): {e}")
except Exception as e:
    print(e)
finally:
    print("Transaction End!")


ali.save_record(str(ali))
sara.save_record(str(sara))
ali.save_record(f"Total Balance: {ali + sara}")
print(f"Total Balance: {ali + sara}")

print(sara)                
print(ali) 


try:
    with open("Week_02/accounts.txt" , "r") as f:
        print(f.read())
except FileNotFoundError:
    print("File Not Found")         