import tkinter as tk,time
from tkinter import ttk
from model import score,TEXT

def main():
 root=tk.Tk();root.title('Type Sprint');root.geometry('760x500');frame=ttk.Frame(root,padding=30);frame.pack(fill='both',expand=True);ttk.Label(frame,text='Type Sprint',font=('Helvetica',26,'bold')).pack(anchor='w');ttk.Label(frame,text=TEXT,wraplength=680,font=('Helvetica',17)).pack(pady=20);field=tk.Text(frame,height=6,wrap='word',font=('Helvetica',17));field.pack(fill='both',expand=True);result=tk.StringVar(value='Start typing to begin a 60-second round.');ttk.Label(frame,textvariable=result).pack(pady=12);state={'start':None,'done':False}
 def start(event=None):
  if state['start'] is None and not state['done']:state['start']=time.monotonic()
 def tick():
  if state['start'] is not None and not state['done']:
   elapsed=min(60,time.monotonic()-state['start']);typed=field.get('1.0','end-1c');stats=score(TEXT,typed,max(elapsed,.001));result.set(f"{max(0,60-int(elapsed))}s · {stats['wpm']} WPM · {stats['accuracy']}% accuracy")
   if elapsed>=60 or typed==TEXT:state['done']=True;field.configure(state='disabled');result.set(f"Finished · {stats['wpm']} WPM · {stats['accuracy']}% accuracy")
  root.after(100,tick)
 def reset():state.update(start=None,done=False);field.configure(state='normal');field.delete('1.0','end');result.set('Start typing to begin a 60-second round.');field.focus_set()
 field.bind('<KeyPress>',start);ttk.Button(frame,text='New round',command=reset).pack();tick();root.mainloop()
if __name__=='__main__':main()
