import pwinput
from bankconfig import Bank

STAFF_EMAILS = [
    "charles.banks@bank.com"
]

class MyBankApp:
    
    current_user = None
    is_staff_user = False
    bank_db = None
    
    def __init__(self):
        db_config = {'host': 'localhost',
                    'user': 'root', 
                    'password': '', 
                    'db': 'bankapp_db'
                    }
        self.bank_db = Bank(**db_config)
        
        if not self.bank_db._Bank__mycon: 
            print("Could not connect to the database. Please check your db_config details. Exiting...")
            exit()

    def home(self):
        menu_text = """
            Welcome to MyBank App
            1. Sign In
            2. Sign Up (Register)
            3. Exit
            """
        print(menu_text)
        return input("Enter your choice: ")

    def user_home(self):
        menu_text = f"""
        User Dashboard {self.current_user[1]}
        1. View Account Details
        2. Deposit Money
        3. Withdraw Money
        4. Transfer Money
        5. View Transaction History
        6. Sign Out
        """
        print(menu_text)
        return input("Enter your choice: ")

    def staff_home(self):
        menu_text = f"""
Staff Dashboard {self.current_user[1]}
        1. View All Users
        2. Restrict User Account
        3. View Any User's Transactions
        4. Sign Out
        """
        print(menu_text)
        return input("Enter your choice: ")

    def Sign_in(self):
        print("Sign In")
        email = input("Enter your email: ")
        password = pwinput.pwinput("Enter your password: ")
        
        user_data = self.bank_db.sign_in(email, password)
        
        if user_data:
            self.current_user = user_data
            self.is_staff_user = self.current_user[6]
            print(f"Sign in successful {user_data[1]} Welcome.")
            return True
        else:
            print("Invalid email or password. Please try again.")
            return False

    def sign_up(self):
        print("Register New Account")
        fullname = input("Enter your full name: ")
        email = input("Enter your email: ")
        
        password = pwinput.pwinput("Create a password: ")
        account_type = int(input("Enter account type (1.Savings or 2.Current) choose a number: "))
        if account_type == 1:
            account_type = 'savings'
        elif account_type == 2:
            account_type = 'Current'
        else:
            print('invalid')        
        is_staff = email in STAFF_EMAILS

        response = self.bank_db.register_user(fullname, email, password, account_type, is_staff)
        print(response)

    def view_account_details(self):
        print("Your Account Details")
        if self.current_user:
            updated_user = self.bank_db.get_user_by_id(self.current_user[0])
            if updated_user:
                self.current_user = updated_user
                
                details_text = f"""
                    Full Name: {self.current_user[1]}
                    Email: {self.current_user[2]}
                    Account Number: {self.current_user[3]}
                    Account Type: {self.current_user[5]}
                    Current Balance: {self.current_user[4]:.2f}
                    Account Status: {self.current_user[7]}
                    """
                print(details_text)
            else:
                print("Could not fetch updated account details.")
        else:
            print("Error: No user is currently signed in.")
        input("Press Enter to return to home...")

    def handle_deposit(self):
        print("Make a Deposit")
        try:
            amount = float(input("Enter amount to deposit: "))
            if amount > 0:
                if self.bank_db.update_balance(self.current_user[5], amount):
                    self.bank_db.log_transaction(self.current_user[3], self.current_user[4], "deposit", amount, "Deposit into own account")
                    print(f"Successfully deposited {amount:.2f}.")
                else:
                    print("Failed to deposit money. Please try again.")
            else:
                print("Invalid amount. Please enter a positive number.")
        except ValueError:
            print("Invalid input. Please enter a numerical amount.")

    def handlewithdrawal(self):
        print("Make a Withdrawal")
        try:
            amount = float(input("Enter amount to withdraw: "))
            if amount > 0:
                updated_user = self.bank_db.get_user_by_id(self.current_user[0])
                if updated_user:
                    self.current_user = updated_user
                    current_balance = self.current_user[4]
                else:
                    print("Could not retrieve current balance. Withdrawal cancelled.")
                    return

                if amount <= current_balance:
                    if self.bank_db.update_balance(self.current_user[3], -amount):
                        self.bank_db.log_transaction(self.current_user[3], self.current_user[3], "withdrawal", amount, "Withdrawal from own account")
                        print(f"Successfully withdrew {amount:.2f}.")
                    else:
                        print("Failed to withdraw money. Please try again.")
                else:
                    print(f"Insufficient funds. Your current balance is {current_balance:.2f}.")
            else:
                print("Invalid amount. Please enter a positive number.")
        except ValueError:
            print("Invalid input. Please enter a numerical amount.")

    def handle_transfer(self):
        print("Transfer Funds")
        try:
            receiver_acc_num = input("Enter recipient's 10-digit account number: ")
            
            receiver_user = self.bank_db.get_user_by_account_number(receiver_acc_num)
            if not receiver_user:
                print("Recipient account not found.")
                return

            if receiver_acc_num == self.current_user[3]:
                print("Cannot transfer money to your own account using this feature. Use Deposit instead.")
                return

            amount = float(input("Enter amount to transfer: "))
            if amount <= 0:
                print("Invalid amount. Please enter a positive number.")
                return

            updated_sender = self.bank_db.get_user_by_id(self.current_user[0])
            if updated_sender:
                self.current_user = updated_sender
                current_balance = self.current_user[4]
            else:
                print("Could not retrieve your current balance. Transfer cancelled.")
                return

            if amount > current_balance:
                print(f"Insufficient funds. Your current balance is {current_balance:.2f}.")
                return
            
            if self.bank_db.update_balance(self.current_user[3], -amount):
                if self.bank_db.update_balance(receiver_acc_num, amount):
                    self.bank_db.log_transaction(self.current_user[3], receiver_acc_num, "transfer", amount, f"Transfer to {receiver_user[1]} ({receiver_acc_num})")
                    print(f"Successfully transferred {amount:.2f} to {receiver_user[1]}.")
                else:
                    self.bank_db.update_balance(self.current_user[3], amount) 
                    print("Transfer failed. Could not update recipient's balance. Your money has been returned.")
            else:
                print("Transfer failed. Could not withdraw from your account.")
                
        except ValueError:
            print("Invalid input. Please enter a numerical amount.")

    def view_all_users(self):
        print("All Registered Users")
        all_users = self.bank_db.get_all_users()
        if all_users:
            print("ID Full Name Account Number Balance Status")
            for user in all_users:
                print(f"{user[0]} {user[1]} {user[3]} {user[4]:.2f} {user[7]}")
        else:
            print("No users found in the system.")
        input("Press Enter to return to home...")


            # # To restrict a users account number:
            # first we get the ID of that account...
            # then we change the account status...


            # but if the account is not in either active , restricted or closed 
            # then we should print that the input isn't valid
    def restrict_account(self):
        print("Restrict User Account")
        self.view_all_users()
        try:
            user_id = int(input("Enter the ID of the user to change status for: "))
            status = input("Enter new status (active, restricted, closed): ").lower()
            
            if status not in ['active', 'restricted', 'closed']:
                print("Invalid status. Please choose 'active', 'restricted', or 'closed'.")
                return

            response = self.bank_db.restrict_account(user_id, status)
            print(response)
        except ValueError:
            print("Invalid user ID. Please enter a number.")

    def view_any_user_transactions(self):
        print("View Any User's Transactions")
        account_number = input("Enter the 10-digit account number to view transactions for: ")
        
        transactions = self.bank_db.get_user_transactions(account_number)
        if transactions:
            print(f"Transactions for Account {account_number}")
            print("Type Amount Sender Account Receiver Account Date")
            for trans in transactions:
                print(f"{trans[3]} {trans[4]:.2f} {trans[1]} {trans[2]} {trans[6]}")
        else:
            print(f"No transactions found for account {account_number}.")
        input("Press Enter to return to home...")


    def execute_the_loops(self):
        while True:
            if self.current_user:
                if self.is_staff_user:
                    choice = self.staff_home()
                    if choice == '1':
                        self.view_all_users()
                    elif choice == '2':
                        self.restrict_account()
                    elif choice == '3':
                        self.view_any_user_transactions()
                    elif choice == '4':
                        self.current_user = None
                        self.is_staff_user = False
                        print("Signed out successfully.")
                    else:
                        print("Invalid choice. Please try again.")
                else:
                    choice = self.user_home()
                    if choice == '1':
                        self.view_account_details()
                    elif choice == '2':
                        self.handle_deposit()
                    elif choice == '3':
                        self.handlewithdrawal()
                    elif choice == '4':
                        self.handle_transfer()
                    elif choice == '5':
                        self.view_any_user_transactions()
                    elif choice == '6':
                        self.current_user = None
                        print("Signed out successfully.")
                    else:
                        print("Invalid choice. Please try again.")
            else:
                choice = self.home()
                if choice == '1':
                    self.Sign_in()
                elif choice == '2':
                    self.sign_up()
                elif choice == '3':
                    print("Thank you for using MyBank App, Goodbye, i hope to see you again.")
                    exit()
                else:
                    print("Invalid choice. Please try again.")

if __name__ == "__main__":
    charles_bankapp = MyBankApp()
    charles_bankapp.execute_the_loops()
