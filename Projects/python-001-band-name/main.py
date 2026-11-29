def band_name(city,pet):
    parts=[str(city).strip(),str(pet).strip()]
    if not all(parts):raise ValueError('Enter both a city and a pet name.')
    return ' '.join(parts)
def main():print('Your band name:',band_name(input('City: '),input('Pet name: ')))

if __name__ == "__main__":
    try:main()
    except (EOFError,KeyboardInterrupt):print("\nGoodbye.")
    except ValueError as exc:print("Input error:",exc)
