calc = 'yes'
def get_number(message):
    number=float(input(message))
    if number.is_integer():
        return int(number)
    else:
        return number

while calc == 'yes':
   operator = input('Type what you want to do: Add, Subtract, Multiply, Divide: ').lower()
   if operator == 'add':
     value = get_number('Enter first value: ')
     value2 = get_number('Enter second value: ')
     result = value + value2
     print('The result is ', result)

   elif operator == 'subtract':
      value = get_number('Enter first value: ')
      value2 = get_number('Enter second value: ')
      result = value - value2
      print('The result is ', result)

   elif operator == 'multiply':
        value = get_number('Enter first value: ')
        value2 = get_number('Enter second value: ')
        result = value * value2
        print('The result is ', result)

   elif operator == 'divide':
        value = get_number('Enter first value: ')
        value2 = get_number('Enter second value: ')
        result = value / value2
        print('The result is ', result)

   else:
       print('Invalid, please retry')
   calc = input('Do you need anything else: ').lower()