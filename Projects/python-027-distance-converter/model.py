from decimal import Decimal
def convert(value,direction='miles_to_km'):
 value=Decimal(str(value))
 if not value.is_finite()or value<0:raise ValueError('Use a nonnegative finite distance.')
 if direction=='miles_to_km':return value*Decimal('1.609344')
 if direction=='km_to_miles':return value/Decimal('1.609344')
 raise ValueError('Unknown conversion direction.')
