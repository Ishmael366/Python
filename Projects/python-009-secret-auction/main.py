from decimal import Decimal
def winning_bid(bids):
    if not bids:raise ValueError('At least one bid is required.')
    clean=[]
    for name,amount in bids:
        value=Decimal(str(amount))
        if not name.strip()or not value.is_finite()or value<0:raise ValueError('A bid needs a name and a nonnegative finite amount.')
        clean.append((name.strip(),value))
    return max(clean,key=lambda item:item[1])
def main():
    bids=[]
    while True:
        name=input('Bidder name: ');amount=input('Bid amount: ');winning_bid([(name,amount)]);bids.append((name,amount))
        if input('Another bidder? yes/no: ').strip().lower()!='yes':break
        print('\n'*35)
    name,amount=winning_bid(bids);print(f'{name} wins at ${amount:.2f}. First bidder wins a tied bid.')

if __name__ == "__main__":
    try:main()
    except (EOFError,KeyboardInterrupt):print("\nGoodbye.")
    except ValueError as exc:print("Input error:",exc)
