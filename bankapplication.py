class Bank:
    Bname='Marathalli'
    IFSC='CNRB1023'
    ROI=0.07
    def __init__(self,name,phno,adharno,gender,balance,pin):
        self.name=name
        self.phno=phno
        self.adharno=adharno
        self.gender=gender
        self.balance=balance
        self.pin=pin
    def Details(self):
        print(f'name = {self.name}')
        print(f'phno = {self.phno}')
        print(f'adharno = {self.adharno}')
        print(f'gender = {self.gender}')
    @classmethod
    def updateBranch(cls):
        cls.Branch="WhiteField"
    def Withdraw(self):
        count=3
        while count!=0:
            print(f'Number of attempts is {count}')
            if self.Password()==self.pin:
                amount=int(input("Enter the amount to be withdrawed:"))
                if self.balance>=amount:
                    if 100<amount<10000:
                        if amount%100==0:
                           self.balance-=amount
                           print("Debited successfully")
                           print(f'Available amount after withdrawl is:{self.balance}')
                           break
                        else:
                            print("Incorrect denominations")
                    else:
                       print("Enter valid amount")
                else:
                   print("Insufficient Bank balance")
            else:
              print("Invalid pin")
              count-=1
        else:
          print('Try again after 24 hours')
    def Deposit(self):
       cash=int(input("Enter the amount to be deposited:"))
       if 100<=cash<=10000:
           if cash%100==0:
               self.balance+=cash
               print("Amount Credited Successfully")
               print(f'Updated Balance is:{self.balance}')
           else:
               print("Incorrect denomination")
       else:
           print("Enter valid amount")
    def CheckBalance(self):
      count=3
      while count!=0:
          print(f'Number of attempts is {count}')
          if self.Password()==self.pin:
              print(f'Available Balance is {self.balance}')
              break
          else:
              print("Invalid pin")
              count-=1
      else:
         print('Try again after 24 hours')
    @staticmethod       
    def Password():
      a=int(input('Enter 4 digit pin:'))
      return a
    def ChangePin(self):
      if self.Password()==self.pin:
          self.pin=int(input('Enter 4 digit pin:'))
user1=Bank('sindhoo',1234567890,123456789012,'Female',20000,1234)
user2=Bank('shreya',9876543210,321654987023,'Female',30000,4321)
user3=Bank('nidhi',9999999999,258796412365,'Female',40000,1111)
user1.Withdraw()

        
