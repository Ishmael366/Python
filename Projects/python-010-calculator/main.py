from decimal import Decimal
def calculate(a,operator,b):
    a,b=Decimal(str(a)),Decimal(str(b))
    if not a.is_finite()or not b.is_finite():raise ValueError('Use finite numbers.')
    if operator=='+':return a+b
    if operator=='-':return a-b
    if operator=='*':return a*b
    if operator=='/':
        if not b:raise ValueError('Cannot divide by zero.')
        return a/b
    raise ValueError('Choose +, -, *, or /.')
def main():
    value=input('First number: ')
    while True:
        value=calculate(value,input('Operation (+ - * /): '),input('Next number: '));print('Result:',value)
        if input('Continue with this result? yes/no: ').strip().lower()!='yes':return

if __name__ == "__main__":
    try:main()
    except (EOFError,KeyboardInterrupt):print("\nGoodbye.")
    except ValueError as exc:print("Input error:",exc)
