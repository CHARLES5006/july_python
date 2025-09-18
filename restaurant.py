print('WELCOME TO cshap RESTAURANT 🍴🍗')

meals = ['rice','beans','eba','fufu','semo','amala' '']
soups = ['efo-riro', 'ewedu','egusi','sauce','goat_stew' '']
proteins =['chicken','turkey','beef','egg','ponmo','eja','fish' '']

req_meal = input('Meal: ')
req_soup = input('soup: ')
req_protein = input('Protein: ')

if req_meal.lower().strip() in meals  and req_soup.lower().strip() in soups and req_protein.lower().strip() in proteins:
  print('request available... proceed to payment gateway 💲')
  payment = float(input('make payment(N5000): '))
  if payment == 5000:
    print("Take your meal \n Thank you for the patronage🤝 \n\t see you next time 😉  ")
  elif payment > 5000:
    change = payment - 5000 
    print(f"Take your food and wait for your {change} change please")
  elif payment < 5000:
    balance = 5000 - payment
    print(f"Insufficient cash you need {balance} to get this purchase done ☹😔")
  else: 
    print("What are you trying to do ? this system can't be breached 😈😈 ")
else: 
  print("request not available")      
