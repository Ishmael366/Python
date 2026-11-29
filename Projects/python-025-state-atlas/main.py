import tkinter as tk
from tkinter import filedialog,messagebox
from model import Atlas

def main():
 model=Atlas();root=tk.Tk();root.title('State Atlas');root.configure(bg='#edf2ee');tk.Label(root,text='State Atlas',font=('Arial',28,'bold'),bg='#edf2ee').pack(pady=12);tk.Label(root,text='Name all 50 states. Positions form a schematic tile cartogram.',bg='#edf2ee').pack();canvas=tk.Canvas(root,width=880,height=540,bg='#edf2ee',highlightthickness=0);canvas.pack();tiles={}
 for row in model.table.itertuples():
  x=20+row.col*77;y=20+row.row*62;tiles[row.state]=canvas.create_rectangle(x,y,x+72,y+56,fill='#d8e3dc',outline='#a8bcae')
 status=tk.StringVar(value='0 / 50');tk.Label(root,textvariable=status,bg='#edf2ee').pack();value=tk.StringVar();entry=tk.Entry(root,textvariable=value,font=('Arial',18));entry.pack(pady=10);entry.focus_set()
 def guess(event=None):
  result,message=model.answer(value.get());value.set('')
  if result:
   name,col,row=result;canvas.itemconfigure(tiles[name],fill='#2b6c52');canvas.create_text(56+col*77,48+row*62,text=name.replace(' ','\n'),fill='white',font=('Arial',9),width=68)
  status.set(f'{len(model.found)} / 50 · {message}')
  if len(model.found)==50:messagebox.showinfo('Complete','All 50 states found.')
 def export():
  path=filedialog.asksaveasfilename(defaultextension='.csv',initialfile='missed-states.csv')
  if path:
   try:model.save_missed(path);status.set('Missed states exported')
   except FileExistsError:messagebox.showerror('File exists','Choose a new filename to preserve the existing file.')
 entry.bind('<Return>',guess);tk.Button(root,text='Check state',command=guess).pack();tk.Button(root,text='Export missed states',command=export).pack(pady=10);root.mainloop()
if __name__=='__main__':main()
