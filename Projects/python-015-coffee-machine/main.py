from decimal import Decimal
MENU={'espresso':({'water':50,'coffee':18},Decimal('1.50')),'latte':({'water':200,'milk':150,'coffee':24},Decimal('2.50')),'cappuccino':({'water':250,'milk':100,'coffee':24},Decimal('3.00'))}
def purchase(stock,drink,payment):
    if drink not in MENU:raise ValueError('Unknown drink.')
    payment=Decimal(str(payment));recipe,price=MENU[drink]
    if not payment.is_finite()or payment<0:raise ValueError('Use a nonnegative finite payment.')
    missing=[k for k,v in recipe.items()if stock.get(k,0)<v]
    if missing:return False,payment,'Not enough '+', '.join(missing)
    if payment<price:return False,payment,'Insufficient payment'
    for key,value in recipe.items():stock[key]-=value
    stock['money']=stock.get('money',Decimal('0'))+price
    return True,payment-price,'Enjoy your '+drink
def coins():
    total=Decimal('0')
    for name,value in [('quarters','.25'),('dimes','.10'),('nickels','.05'),('pennies','.01')]:
        count=int(input(name+': '))
        if count<0:raise ValueError('Coin counts cannot be negative.')
        total+=Decimal(value)*count
    return total
def main():
    stock={'water':300,'milk':200,'coffee':100,'money':Decimal('0')}
    while True:
        drink=input('Espresso, latte, cappuccino, report, or off: ').strip().lower()
        if drink=='off':return
        if drink=='report':print(stock);continue
        if drink not in MENU:print('Unknown drink.');continue
        success,change,message=purchase(stock,drink,coins());print(message,f'Return: ${change:.2f}')

if __name__ == "__main__":
    try:main()
    except (EOFError,KeyboardInterrupt):print("\nGoodbye.")
    except ValueError as exc:print("Input error:",exc)
