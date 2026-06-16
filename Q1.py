class BankAccount:
    __balance = 1000

    def deposit(self , amount):
        self.__balance += amount
        print(self.__balance)
    
    def withdraw(self , amount):
        if self.__balance >= amount:
            self.__balance -= amount
            print(self.__balance)
        else:
            print("insufficient balance")

    def get_balance(self):
        print("balance : " , self.__balance)

n = BankAccount()
n.deposit(100)
n.withdraw(200)
n.get_balance()
        
    

        
