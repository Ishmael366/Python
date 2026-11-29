import tkinter as tk
from tkinter import ttk
from model import convert
def main():
 root=tk.Tk();root.title('Distance Converter');frame=ttk.Frame(root,padding=28);frame.pack();value=tk.StringVar(value='1');direction=tk.StringVar(value='Miles → kilometres');result=tk.StringVar(value='Enter a distance.');ttk.Label(frame,text='Convert a distance',font=('Arial',18)).grid(row=0,columnspan=2,pady=(0,18));ttk.Entry(frame,textvariable=value,width=22).grid(row=1,column=0);ttk.Combobox(frame,textvariable=direction,values=['Miles → kilometres','Kilometres → miles'],state='readonly',width=23).grid(row=1,column=1,padx=8)
 def calculate():
  try:
   out=convert(value.get(),'miles_to_km'if direction.get().startswith('Miles')else'km_to_miles');result.set(f'{out:.4f} '+('km'if direction.get().startswith('Miles')else'miles'))
  except Exception:result.set('Enter a valid, nonnegative distance.')
 ttk.Button(frame,text='Convert',command=calculate).grid(row=2,columnspan=2,pady=18);ttk.Label(frame,textvariable=result).grid(row=3,columnspan=2);root.bind('<Return>',lambda e:calculate());root.mainloop()
if __name__=='__main__':main()
