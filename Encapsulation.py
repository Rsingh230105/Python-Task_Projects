class Bank:
    
    def __init__(self,name,balance):
        self.name = name
        self.__balance = balance
    
    ## Getter
    def get_balance(self):
        return self.__balance
    
    ## Setter
    def set_balance(self,balance):
        self.__balance = balance
        
    def __isServerLive(self):
        return True
        
    def deposit(self,amount):
        if self.__isServerLive():
            self.__balance += amount
            print(f"Deposit money: {amount} and current balance is = {self.__balance}\n")
        else:
            print("Server is down")
        
    def withdraw(self,amount):
        if self.__balance >= amount:
            self.__balance -= amount
            print(f"Withdraw money: {amount} and  current balance is = {self.__balance}\n")
        else:
            print("Insufficient balance")
    
    
        
    
a = Bank("Ravi",1000)
a.deposit(500)
a.get_balance()
a.withdraw(500)
 