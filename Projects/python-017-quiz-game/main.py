import argparse,json
QUESTIONS=[{'question':'Python lists can be changed after creation.','answer':True},{'question':'A triangle has four sides.','answer':False},{'question':'Zero is an even integer.','answer':True},{'question':'The Earth has two moons.','answer':False},{'question':'A byte contains eight bits.','answer':True}]
def parse_answer(value):
    normalized=value.strip().lower()
    if normalized in ('true','t','yes','y'):return True
    if normalized in ('false','f','no','n'):return False
    raise ValueError('Answer true or false.')
class Quiz:
    def __init__(self,questions):
        if not questions or any(not isinstance(q.get('question'),str)or type(q.get('answer'))is not bool for q in questions):raise ValueError('Use question strings and boolean answers.')
        self.questions,self.position,self.score=list(questions),0,0
    def submit(self,answer):
        if type(answer)is not bool:raise ValueError('Use a boolean answer.')
        if self.position>=len(self.questions):raise ValueError('The quiz is complete.')
        correct=answer==self.questions[self.position]['answer'];self.position+=1;self.score+=int(correct);return correct
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--questions',help='JSON file of question/answer objects');args=parser.parse_args();quiz=Quiz(json.loads(open(args.questions,encoding='utf-8').read())if args.questions else QUESTIONS)
    while quiz.position<len(quiz.questions):
        print(quiz.questions[quiz.position]['question'])
        try:print('Correct!'if quiz.submit(parse_answer(input('True/false: ')))else'Incorrect.');print(f'Score: {quiz.score}/{quiz.position}')
        except ValueError as exc:print(exc)
    print(f'Final score: {quiz.score}/{len(quiz.questions)}')

if __name__ == "__main__":
    try:main()
    except (EOFError,KeyboardInterrupt):print("\nGoodbye.")
    except ValueError as exc:print("Input error:",exc)
