import mysql.connector as sql 
import pwinput as pw          
import random                

class Bank: 
    __mycon = None    
    __mycursor = None 

    def __init__(self, **collect):
        """
        This is the very first thing that runs when you start your bank app.
        It connects to your MySQL database.
        """
        try:
            self.__mycon = sql.connect(
                host=collect.get('host', '127.0.0.1'),
                port=collect.get('port', '3306'),
                user=collect.get('user', 'root'),
                password=collect.get('password'),
                db=collect.get('db', 'bankapp_db') 
            )
            self.__mycon.autocommit = True
            self.__mycursor = self.__mycon.cursor() 
            print("Database connection successful.")
        except Exception as e:
            print(f'Error during database connection: {e}')
            self.__mycon = None 
            self.__mycursor = None 

    
    
    def generate_account_number(self):
    

        minimumAccountNumber= 1000000000  
        maximumAccountNumber = 1999999999  

        while True: 
            random_int = random.randint(minimumAccountNumber, maximumAccountNumber)
            
            account_number = str(random_int).zfill(10) 
            
            if not self.get_user_by_account_number(account_number):
                return account_number 

    def register_user(self, fullname, email, password, account_type, is_staff=False):
        
        try:
            account_number = self.generate_account_number() 
            
            query = """
                INSERT INTO users(fullname, email, password, account_number, account_type, is_staff) 
                VALUES(%s, %s, %s, %s, %s, %s)
            """
            self.__mycursor.execute(query, (fullname, email, password, account_number, account_type, is_staff))
            
            return f"Registration successful{fullname} Your account number is: {account_number}"
        except Exception as e: 
            return f"Error during user registration: {e}"

    def sign_in(self, email, password):
    
        try:
            query = "SELECT id, fullname, email, account_number, balance, account_type, is_staff, account_status FROM users WHERE email=%s AND password = %s"
            values = (email, password)
            self.__mycursor.execute(query, values)
            user = self.__mycursor.fetchone()
            return user
        except Exception as e:
            print(f"An error occurred during sign-in: {e}")
            return None

    def get_user_by_account_number(self, account_number):
        
        try:
            query = "SELECT id, fullname, email, account_number, balance, account_type, is_staff, account_status FROM users WHERE account_number = %s"
            self.__mycursor.execute(query, (account_number,))
            return self.__mycursor.fetchone() # Get just one user(the first person you see on the list )
        except Exception as e:
            print(f"Error fetching user by account number: {e}")
            return None
            
    def get_user_by_id(self, user_id):
        
        try:
            query = "SELECT id, fullname, email, account_number, balance, account_type, is_staff, account_status FROM users WHERE id = %s"
            self.__mycursor.execute(query, (user_id,))
            return self.__mycursor.fetchone()
        except Exception as e:
            print(f"Error fetching user by ID: {e}")
            return None
    
    def update_balance(self, account_number, amount):
        try:
            user = self.get_user_by_account_number(account_number)
            if user and user[7] == 'restricted' and amount < 0:
                print(f"Cannot process withdrawal/transfer: account {account_number} is restricted.")
                return False
            
            query = "UPDATE users SET balance = balance + %s WHERE account_number = %s"
            self.__mycursor.execute(query, (amount, account_number))
            return True 
        except Exception as e:
            print(f"Error updating balance: {e}")
            return False 

    
    def log_transaction(self, sender_acc_num, receiver_acc_num, transaction_type, amount, details=""):
        try:
            query = """
                INSERT INTO transactions(sender_account_number, receiver_account_number, transaction_type, amount, details)
                VALUES(%s, %s, %s, %s, %s)
            """
            self.__mycursor.execute(query, (sender_acc_num, receiver_acc_num, transaction_type, amount, details))
            return True 
        except Exception as e:
            print(f"Error during transaction record: {e}")
            return False      

    def restrict_account(self, user_id, status):
        
        try:
            query = "UPDATE users SET account_status = %s WHERE id = %s"
            self.__mycursor.execute(query, (status, user_id))
            return f"Account status for user ID {user_id} updated to '{status}'."
        except Exception as e:
            return f"Error restricting account: {e}"

    def get_all_users(self):

        try:
            query = "SELECT id, fullname, email, account_number, balance, account_type, is_staff, account_status, created_at FROM users"
            self.__mycursor.execute(query)
            return self.__mycursor.fetchall() 
        except Exception as e:
            print(f"Error retrieving all users: {e}")
            return [] 

    def get_user_transactions(self, account_number):
    
        try:
            query = """
                SELECT id, sender_account_number, receiver_account_number, transaction_type, amount, details, transaction_date 
                FROM transactions 
                WHERE sender_account_number = %s OR receiver_account_number = %s
                ORDER BY transaction_date DESC # Show the newest transactions first
            """
            self.__mycursor.execute(query, (account_number, account_number))
            return self.__mycursor.fetchall() 
        except Exception as e:
            print(f"Error retrieving transactions: {e}")
            return [] 
