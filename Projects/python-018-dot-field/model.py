import random
PALETTE=('#b96b53','#ddb478','#6f8c79','#4d6371','#bf8b9d','#b7b77c','#536b4e','#e3d3ae')
def dots(rows=10,columns=10,spacing=35,seed=None):
 if min(rows,columns,spacing)<=0:raise ValueError('Dimensions must be positive.')
 rng=random.Random(seed)
 return [((c-(columns-1)/2)*spacing,((rows-1)/2-r)*spacing,rng.choice(PALETTE))for r in range(rows)for c in range(columns)]
