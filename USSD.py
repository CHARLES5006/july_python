# all_ussd ={
#       "available_ussd" :'*140#',
#       "data_plan" :'*312#',
#       "Recharge" :'*311#',
#       "Borrow_airtime" :'*303#',
#       "Account_bal" : '*310#',
#       "Data_Balance" : '*323#',
#       "Me2U" : '*321#',      
# }
# data_plans=[' 1 My Area,''2 data plans' ,'3 18GB @N5000',  '4 10gb@N3000','5  3.5GB+3.5GB@N1500','6  2GB+2GB@N750', '7  1GB+1GB@N500','8 1.5GB@N350']






# print('welcome to our ussd app' )
# def new_codes():
#       ENTER_USSD = input(" enter your USSD code:  ").strip
#       # while ENTER_USSD == "*140#":
#             # ENTER_USSD -=1
#       print('''
#                   Our New Codes Are. For
#                   1 Data Plans *312#
#                   2 Recharge *311#  
#                   3 Borrow Airtime *310# 
#                   4 Account bal *310# 
#                   5 Data Balance *323#  
#                   6 Me2U *321#
#             ''') 
#       ENTER_USSD = input(" enter your USSD code:  ").strip
#       data_dashboard()

# def data_dashboard():
#       if ENTER_USSD == "*312#":
#             dataplan()
            
#       elif ENTER_USSD == Recharge:
#                   print('OBS: This is a new service operation so you need to specify a message here in your own language .')
#                   exit()   
#       elif ENTER_USSD == Borrow_airtime:
#             borrow = ("""
#                   Airtel Extra Credit
#                   0. Borrow Talk time
#                   1. Eligibility and help
#                   2. borrow Airtime
#                   3. repay credit
#                   4. borrow data
#                   5. suspend service
#                   reply
#                   *next """)     
#             borrow.capitalize 
#             print(borrow)
#       decide()
#       data_dashboard()






global balance 
balance = 0
def data_dashboard():
      USSD = input('Enter Ussd: ')
      if USSD == '*140#':
            print('''welcome to our ussd app
                  
                   1 Data Plans *312#
                   2 Recharge *311#  
                   3 Borrow Airtime *310# 
                   4 Account bal *310# 
                   5 Data Balance *323#  
                   6 Me2U *321#
                  
                  
                  
                  ''' )
      option =  input('choice: ')
      if option == '1':
            dataplan()
      elif option == '2':
            Recharge()
def dashboard():
      print('''
      1. GOTO Dataplan
      2. GOTO Recharge 
      3. exit
      ''')

      user =input ('choose option: ')
      if user == '1':
            data_dashboard()
      elif user == '2':
            checkBalance()
      elif user == '3': 
            exit()       



      

def dataplan():
      global balance 
      balance = 0
      # global balance
      print(''' 
                  1 My Area 
                  2 data plans 
                  3 18GB @N5000 
                  4 10gb@N3000  
                  5 3.5GB+3.5GB@N1500  
                  6 2GB+2GB@N750  
                  7 1GB+1GB@N500 
                  8 1.5GB@N350
                  ''')
      user = input('select a data plan ').strip()
      if user == "1":
                  print("oops you're not qualified for this data offer...press enter to go back to dashboard or press cancel to exit")
                  input('press 1 to go back to the dashboard or press cancel to exit')
      elif user  == '3':
            if balance >= 5000:
                  print('Subscription Successful')
            elif balance <5000:
                  print('Insufficient Funds')
                  user =input('click 4 to recharge your account ').strip()
                  if user == "4": 
                        user = input("press 1 to recharge or click cancel to exit"  )
                        if user == "1":
                              Recharge()
                        else:
                              exit()   
      elif user == '4':
            if balance >3000:
                  balance = balance -3000 
                  print(f'your purchase of 3.5gb @3000 was successful your balances are{balance}')
            user = input ('press 1 to continue or press 3 to cancel ,')
            if user == 1:
                  dashboard()
            else:
                  exit            

                              

def Recharge():
            global balance 
            balance = 0
            print('Recharge your Account: ')
            Amount = float( input('Enter amount:  '))
            balance = Amount + balance

            print(f'Recharge of {Amount} successful,your current balance is {balance} ')
            user = input('''
                        1. purchase dataplan
                        2. cancel
                        ''')
            if user == '1':
                  dataplan()
            else:
                  exit()      

def checkBalance():
      print(f'Your Balance is {balance}')
      decide()

def decide():
      user =input('Press enter to continue transaction or 1 to exit')
      if user =='1':
            exit()
      else: dashboard()      
dataplan()   

# new_codes()            
#       if user == "2":
#             print("""
#                         1 Daily Plan
#                         2 Binge Plans 
#                         3 Weekly Plans 
#                         4 Monthly Plans
#                         5 Big Monthly Plans
#                         6 3months+ Plans
#                         7 Social Plans
#                         8 Everyday Plan
#                         22 back
#                         0 menu """)
#       if user == "3":
#                   print 
# def decide():
#       user == input('press enter to continue transaction or 1 to exit :')
#       if user == '1':
#             exit()
#       else:
#             data_dashboard()  
2
# data_dashboard()
# else:
#       print('Invalid code')
