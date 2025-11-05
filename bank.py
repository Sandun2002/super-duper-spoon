from sampath.account import Account
from sampath.user import User
from sampath.current import Current

users =[]
accounts = []


def find_user(nic):
    for user in users:
        if user.get_id() == nic:
            return user

while True:
    print("""
    1.Press 1 to create an a user 
    2.Press 2 to create an Account
    3.press 3 to create a Current Account
    """)

    choice = int(input("Enter User Choice "))

    if choice == 1:
        name = input("Enter a Name : ")
        nic= int(input("Enter a ID :"))
        user = User(name,nic)
        users.append(user)
        print(user)

    if choice == 2:
        account_no = input("Enter a account NO :")
        balance = float(input("Enter Balance :"))
        branch = input("Enter Branch :")
        atm_card_no = input("Enter a ATM card no :")

    if choice == 3:
        account_no = input("Enter a account NO :")
        balance = float(input("Enter Balance :"))
        branch = input("Enter Branch :")
        atm_card_no = input("Enter a ATM card no :")