select = input("select option: ")
money = 111

if(select == 'withdraw'):
    b =int(input('enter the amount'))
    money -= b  
    print(money)
if(select == 'deposit money'):
    a = int(input('enter the amount'))
    money += a  
    print(money)
if(select == 'check balence'):
    print(money)
else:
    print("pin invalid")

