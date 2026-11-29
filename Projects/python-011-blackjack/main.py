import secrets
RANKS=('2','3','4','5','6','7','8','9','10','J','Q','K','A')
def score(hand):
    if any(str(c)not in RANKS for c in hand):raise ValueError('Invalid card rank.')
    values=[11 if str(c)=='A'else 10 if str(c)in'JQK'else int(c)for c in hand];total=sum(values)
    for value in values:
        if total>21 and value==11:total-=10
    return total
def result(player,dealer):
    p,d=score(player),score(dealer);pn=p==21 and len(player)==2;dn=d==21 and len(dealer)==2
    if p>21:return 'lose'
    if pn and not dn:return 'win'
    if dn and not pn:return 'lose'
    if d>21:return 'win'
    return 'draw'if p==d else'win'if p>d else'lose'
def main():
    player=[secrets.choice(RANKS)for _ in range(2)];dealer=[secrets.choice(RANKS)for _ in range(2)]
    while score(player)<21:
        print('You:',player,'Score:',score(player),'Dealer shows:',dealer[0])
        if input('Hit or stand: ').strip().lower()!='hit':break
        player.append(secrets.choice(RANKS))
    if score(player)<=21:
        while score(dealer)<17:dealer.append(secrets.choice(RANKS))
    print('You:',player,score(player),'Dealer:',dealer,score(dealer),'Result:',result(player,dealer))

if __name__ == "__main__":
    try:main()
    except (EOFError,KeyboardInterrupt):print("\nGoodbye.")
    except ValueError as exc:print("Input error:",exc)
