from decimal import Decimal,ROUND_HALF_UP
def split_bill(bill,tip_percent,people):
    bill,tip=Decimal(str(bill)),Decimal(str(tip_percent))
    if not bill.is_finite() or not tip.is_finite() or bill<0 or tip<0 or people<1:raise ValueError('Use a nonnegative bill/tip and at least one person.')
    cents=int((bill*(1+tip/100)*100).quantize(Decimal('1'),rounding=ROUND_HALF_UP))
    share,extra=divmod(cents,people)
    return [Decimal(share+(i<extra))/100 for i in range(people)]
def main():
    amounts=split_bill(input('Bill: '),input('Tip percent: '),int(input('People: ')))
    for i,amount in enumerate(amounts,1):print(f'Person {i}: ${amount:.2f}')

if __name__ == "__main__":
    try:main()
    except (EOFError,KeyboardInterrupt):print("\nGoodbye.")
    except ValueError as exc:print("Input error:",exc)
