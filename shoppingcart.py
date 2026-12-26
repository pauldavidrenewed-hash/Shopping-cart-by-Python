#shopping cart program
item = input('what would you like to order?')
price = 6075.99
print (f'price of a {item} is $6075.99')
quantity = int(input(f'How many {item}s would you like to order?'))
total = price * quantity
print(f'Total is ${total}. Make payment to "7039011004 MONIEPOINT"')
payment_made = input('have you made payment?')
if payment_made == 'yes':
    print('payment made')
elif payment_made == 'no':
    print('payment not yet made')
else:
    print('input a valid answer')
