import tkinter as tk
from tkinter import ttk
import threading,queue,time
from model import Quiz,SAMPLE,online_questions

def main():
 root=tk.Tk();root.title('True or False');root.geometry('650x500');frame=ttk.Frame(root,padding=28);frame.pack(fill='both',expand=True)
 quiz=Quiz(SAMPLE);bank=SAMPLE;messages=queue.Queue();state={'locked':False,'busy':False,'last_fetch':0,'timer':None}
 question=tk.StringVar();score=tk.StringVar();feedback=tk.StringVar(value='Original practice questions · optional online trivia below.')
 ttk.Label(frame,text='True or False',font=('Helvetica',25,'bold')).pack(anchor='w');ttk.Label(frame,textvariable=score).pack(anchor='w',pady=10)
 ttk.Label(frame,textvariable=question,font=('Helvetica',23),wraplength=570,justify='center').pack(fill='both',expand=True,pady=20)
 controls=ttk.Frame(frame);controls.pack();buttons=[]
 def render():
  state['locked']=False;score.set(f'Score {quiz.score} · Question {min(quiz.index+1,len(quiz.questions))} of {len(quiz.questions)}')
  question.set(quiz.current['question'] if quiz.current else f'Finished! {quiz.score} of {len(quiz.questions)} correct.')
  for button in buttons:button.configure(state='normal' if quiz.current else 'disabled')
 def choose(value):
  if state['locked'] or quiz.current is None:return
  state['locked']=True;correct=quiz.answer(value);feedback.set('Correct.' if correct else 'Not this time.')
  for button in buttons:button.configure(state='disabled')
  state['timer']=root.after(650,render)
 for label,value in [('True',True),('False',False)]:
  button=ttk.Button(controls,text=label,command=lambda v=value:choose(v));button.pack(side='left',padx=12);buttons.append(button)
 def restart():
  nonlocal quiz
  if state['timer'] is not None:root.after_cancel(state['timer']);state['timer']=None
  quiz=Quiz(bank);feedback.set('A fresh round.');render()
 def fetch():
  if state['busy']:return
  if time.monotonic()-state['last_fetch']<5:feedback.set('Wait a few seconds before loading another online set.');return
  state['busy']=True;state['last_fetch']=time.monotonic();online.configure(state='disabled');feedback.set('Loading online trivia…')
  def work():
   try:messages.put((True,online_questions()))
   except Exception as e:messages.put((False,str(e)))
  threading.Thread(target=work,daemon=True).start()
 def poll():
  nonlocal bank
  try:
   ok,result=messages.get_nowait();state['busy']=False;online.configure(state='normal')
   if ok:bank=result;restart();feedback.set('Online trivia from Open Trivia DB · CC BY-SA 4.0')
   else:feedback.set('Online questions unavailable. Practice set remains available.')
  except queue.Empty:pass
  root.after(100,poll)
 ttk.Label(frame,textvariable=feedback,wraplength=570).pack(pady=15)
 actions=ttk.Frame(frame);actions.pack();ttk.Button(actions,text='Restart round',command=restart).pack(side='left',padx=8)
 online=ttk.Button(actions,text='Load online trivia',command=fetch);online.pack(side='left',padx=8)
 ttk.Label(frame,text='Online data: opentdb.com · Creative Commons BY-SA 4.0',font=('Helvetica',10)).pack(pady=10);render();poll();root.mainloop()
if __name__=='__main__':main()
