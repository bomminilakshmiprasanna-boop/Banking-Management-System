import json
import os

FILE_NAME = "accounts.json"

def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}

def save_data(accounts):
    with open(FILE_NAME, "w") as file:
        json.dump(accounts, file, indent=4)

accounts = load_data()

def create_account():
    acc_no = input("Enter Account Number: ")

    if acc_no in accounts:
        print("Account already exists!")
        return

    name = input("Enter Customer Name: ")
    mobile = input("Enter Mobile Number: ")
    address = input("Enter Address: ")
    balance = float(input("Enter Opening Balance: "))

    accounts[acc_no] = {
        "Name": name,
        "Mobile": mobile,
        "Address": address,
        "Balance": balance
    }

    save_data(accounts)
    print("Account Created Successfully!")

def deposit():
    acc_no = input("Enter Account Number: ")

    if acc_no not in accounts:
        print("Account Not Found!")
        return

    amount = float(input("Enter Deposit Amount: "))
    accounts[acc_no]["Balance"] += amount

    save_data(accounts)
    print("Amount Deposited Successfully!")

def withdraw():
    acc_no = input("Enter Account Number: ")

    if acc_no not in accounts:
        print("Account Not Found!")
        return

    amount = float(input("Enter Withdraw Amount: "))

    if amount > accounts[acc_no]["Balance"]:
        print("Insufficient Balance")
    else:
        accounts[acc_no]["Balance"] -= amount
        save_data(accounts)
        print("Amount Withdrawn Successfully!")

def check_balance():
    acc_no = input("Enter Account Number: ")

    if acc_no in accounts:
        print("Current Balance:", accounts[acc_no]["Balance"])
    else:
        print("Account Not Found!")

def account_details():
    acc_no = input("Enter Account Number: ")

    if acc_no in accounts:
        print("\n----- ACCOUNT DETAILS -----")
        print("Account No :", acc_no)
        print("Name       :", accounts[acc_no]["Name"])
        print("Mobile     :", accounts[acc_no]["Mobile"])
        print("Address    :", accounts[acc_no]["Address"])
        print("Balance    :", accounts[acc_no]["Balance"])
    else:
        print("Account Not Found!")

def transfer_money():
    sender = input("Sender Account Number: ")
    receiver = input("Receiver Account Number: ")

    if sender not in accounts:
        print("Sender Account Not Found!")
        return

    if receiver not in accounts:
        print("Receiver Account Not Found!")
        return

    amount = float(input("Enter Amount: "))

    if amount > accounts[sender]["Balance"]:
        print("Insufficient Balance")
        return

    accounts[sender]["Balance"] -= amount
    accounts[receiver]["Balance"] += amount

    save_data(accounts)
    print("Money Transferred Successfully!")

def delete_account():
    acc_no = input("Enter Account Number: ")

    if acc_no in accounts:
        del accounts[acc_no]
        save_data(accounts)
        print("Account Deleted Successfully!")
    else:
        print("Account Not Found!")

def display_all():
    if len(accounts) == 0:
        print("No Accounts Available")
        return

    print("\n----------- ALL ACCOUNTS -----------")

    for acc, data in accounts.items():
        print("----------------------------------")
        print("Account :", acc)
        print("Name    :", data["Name"])
        print("Mobile  :", data["Mobile"])
        print("Balance :", data["Balance"])

while True:
    print("\n")
    print("======================================")
    print("    BANKING MANAGEMENT SYSTEM")
    print("======================================")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Account Details")
    print("6. Transfer Money")
    print("7. Display All Accounts")
    print("8. Delete Account")
    print("9. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        create_account()
    elif choice == "2":
        deposit()
    elif choice == "3":
        withdraw()
    elif choice == "4":
        check_balance()
    elif choice == "5":
        account_details()
    elif choice == "6":
        transfer_money()
    elif choice == "7":
        display_all()
    elif choice == "8":
        delete_account()
    elif choice == "9":
        print("Thank You...")
        break
    else:
        print("Invalid Choice")