import tkinter as tk,time
from tkinter import ttk
from model import Session

def main():
 root=tk.Tk();root.title('Keep Writing');root.geometry('820x600');frame=ttk.Frame(root,padding=28);frame.pack(fill='both',expand=True);ttk.Label(frame,text='Keep Writing',font=('Helvetica',26,'bold')).pack(anchor='w');ttk.Label(frame,text='Writing exercise: pause for five seconds and the current text disappears. Copy anything you want to keep before pausing.',wraplength=740).pack(anchor='w',pady=12)
 editor=tk.Text(frame,wrap='word',font=('Helvetica',19),undo=False);editor.pack(fill='both',expand=True);status=tk.StringVar(value='Start writing when you are ready.');ttk.Label(frame,textvariable=status).pack(anchor='w',pady=12);session=Session();state={'internal':False}
 def changed(event=None):
  if editor.edit_modified():
   if not state['internal']:session.update(editor.get('1.0','end-1c'),time.monotonic())
   editor.edit_modified(False)
 def tick():
  now=time.monotonic()
  if session.tick(now):state['internal']=True;editor.delete('1.0','end');editor.edit_modified(False);state['internal']=False;status.set('The pause cleared this round. Start a new thought.')
  elif session.text:status.set(f'{session.remaining(now):.1f}s until this text clears · {len(session.text.split())} words')
  root.after(50,tick)
 editor.bind('<<Modified>>',changed);tick();editor.focus_set();root.mainloop()
if __name__=='__main__':main()
