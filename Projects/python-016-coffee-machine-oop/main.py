from dataclasses import dataclass
from decimal import Decimal
@dataclass(frozen=True)
class Drink:
    name:str
    water:int
    milk:int
    coffee:int
    price:Decimal
MENU={x.name:x for x in [Drink('espresso',50,0,18,Decimal('1.50')),Drink('latte',200,150,24,Decimal('2.50')),Drink('cappuccino',250,100,24,Decimal('3.00'))]}
class CoffeeMaker:
    def __init__(self):self.resources={'water':300,'milk':200,'coffee':100}
    def can_make(self,drink):return all(self.resources[k]>=getattr(drink,k)for k in self.resources)
    def brew(self,drink):
        if not self.can_make(drink):raise ValueError('Insufficient ingredients.')
        for k in self.resources:self.resources[k]-=getattr(drink,k)
class Register:
    def __init__(self):self.revenue=Decimal('0')
    def accept(self,price,payment):
        payment=Decimal(str(payment))
        if not payment.is_finite()or payment<price:raise ValueError('Insufficient or invalid payment.')
        self.revenue+=price;return payment-price
class CoffeeShop:
    def __init__(self):self.maker,self.register=CoffeeMaker(),Register()
    def order(self,name,payment):
        if name not in MENU:raise ValueError('Unknown drink.')
        drink=MENU[name]
        if not self.maker.can_make(drink):raise ValueError('Insufficient ingredients; payment not collected.')
        change=self.register.accept(drink.price,payment);self.maker.brew(drink);return change
def main():
    shop=CoffeeShop()
    while True:
        choice=input('Espresso, latte, cappuccino, report, or off: ').strip().lower()
        if choice=='off':return
        if choice=='report':print(shop.maker.resources,'Revenue:',shop.register.revenue);continue
        try:print('Change:',shop.order(choice,input('Payment amount: ')))
        except ValueError as exc:print(exc)

if __name__ == "__main__":
    try:main()
    except (EOFError,KeyboardInterrupt):print("\nGoodbye.")
    except ValueError as exc:print("Input error:",exc)
