def transform(text,shift):
    result=[]
    for c in text:
        if 'a'<=c<='z':result.append(chr((ord(c)-97+shift)%26+97))
        elif 'A'<=c<='Z':result.append(chr((ord(c)-65+shift)%26+65))
        else:result.append(c)
    return ''.join(result)
def main():
    mode=input('Encode or decode: ').strip().lower()
    if mode not in ('encode','decode'):raise ValueError('Choose encode or decode.')
    text=input('Message: ');shift=int(input('Shift: '));print(transform(text,shift if mode=='encode'else-shift))

if __name__ == "__main__":
    try:main()
    except (EOFError,KeyboardInterrupt):print("\nGoodbye.")
    except ValueError as exc:print("Input error:",exc)
