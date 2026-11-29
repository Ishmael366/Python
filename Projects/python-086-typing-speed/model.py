def score(target,typed,seconds):
 if seconds<=0:raise ValueError('Elapsed time must be positive')
 correct=sum(a==b for a,b in zip(target,typed));return {'wpm':round(correct/5/(seconds/60),1),'accuracy':round(correct/max(len(typed),1)*100,1),'correct_characters':correct,'typed_characters':len(typed)}
TEXT='Small steps become useful habits. Clear words carry good ideas. Take a breath, find your rhythm, and keep going.'
