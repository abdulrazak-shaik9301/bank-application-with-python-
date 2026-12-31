bank_accounts={}
def create_account():
       account_number=int(input("enter account number:"))
       if account_number in bank_accounts:
           print("account already existing")
       else:
           name=input("enter account holder name :")
           bank_accounts[account_number]={"name":name,"balance":0}
           print(f"Account created for {name} and the account number is {account_number}")

def deposit():
    account_number=int(input("enter account number :"))
    if account_number in bank_accounts:
        amount=float(input("enter deposit amount:"))
        if amount>0:
            bank_accounts[account_number]["balance"]+=amount
            print(f"deposited amount {amount} now the current balance is {bank_accounts[account_number]["balance"]}")
        else:
            print("invaild amount")
    else:
        print("incorrect account details")

def withdraw():
    account_number=int(input("enter account number:"))
    if account_number in bank_accounts:
        amount=float(input("enter withdraw amount:"))
        if 0<amount<=bank_accounts[account_number]["balance"]:
            bank_accounts[account_number]["balance"]-=amount
            print(f"you withdrawed {amount} now your current balance is {bank_accounts[account_number]["balance"]}")
        else:
            print("insuffiant amount")
    else:
        print("incorrect account details")

def checkbalance():
    account_number=int(input("enter account number:"))
    if account_number in bank_accounts:
        print(f"Account holder {bank_accounts[account_number]["name"]}")
        print(f"Account balance {bank_accounts[account_number]["balance"]}")
    else:
        print("incorrect account details")

def bank_menu():
    while True:
      print("======BANK MENU=======")
      print("1.create account")
      print("2.deposit")
      print("3.withdraw")
      print("4.checkbalance")
   
      choice=input("enter your choice:")
      if choice=="1":
        create_account()
      elif choice=="2":
        deposit()
      elif choice=="3":
        withdraw()
      elif choice=="4":
        checkbalance()
bank_menu()