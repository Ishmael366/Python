def ending(choices):
    needed=('left','wait','yellow')
    for index,(actual,expected) in enumerate(zip(choices,needed)):
        if actual.strip().lower()!=expected:return ('The marsh closes the trail.','The current carries the boat away.','The chamber is a trap.')[index]
    return 'Treasure found!' if len(choices)==3 else 'The journey is not finished.'
def main():
    prompts=['The trail splits: left or right? ','At the river: swim or wait? ','Choose a chamber: red, blue, or yellow? '];choices=[]
    for prompt in prompts:
        choices.append(input(prompt));result=ending(choices)
        if result!='The journey is not finished.':print(result);return

if __name__ == "__main__":
    try:main()
    except (EOFError,KeyboardInterrupt):print("\nGoodbye.")
    except ValueError as exc:print("Input error:",exc)
