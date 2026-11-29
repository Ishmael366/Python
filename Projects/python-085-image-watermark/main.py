import tkinter as tk
from tkinter import ttk,filedialog,messagebox
from PIL import Image
from model import watermark

def main():
 root=tk.Tk();root.title('Image Signature');frame=ttk.Frame(root,padding=30);frame.pack();path=tk.StringVar();text=tk.StringVar();pos=tk.StringVar(value='bottom-right');opacity=tk.IntVar(value=160)
 ttk.Label(frame,text='Image Signature',font=('Helvetica',24,'bold')).pack(anchor='w');ttk.Label(frame,text='Add text to a copy. The selected original is never overwritten.').pack(pady=10)
 def choose():
  selected=filedialog.askopenfilename(filetypes=[('Images','*.png *.jpg *.jpeg *.webp')])
  if selected:path.set(selected)
 ttk.Button(frame,text='Choose image',command=choose).pack(anchor='w');ttk.Label(frame,textvariable=path,wraplength=500).pack(anchor='w')
 ttk.Label(frame,text='Watermark text').pack(anchor='w',pady=(15,0));ttk.Entry(frame,textvariable=text,width=50).pack(fill='x');ttk.Combobox(frame,textvariable=pos,values=['bottom-right','bottom-left','top-right','top-left'],state='readonly').pack(pady=10);ttk.Scale(frame,from_=0,to=255,variable=opacity).pack(fill='x')
 def save():
  try:
   if not path.get():raise ValueError('Choose an image first')
   with Image.open(path.get()) as img:result=watermark(img,text.get(),int(opacity.get()),pos.get())
   output=filedialog.asksaveasfilename(defaultextension='.png',filetypes=[('PNG','*.png')])
   if not output:return
   from pathlib import Path
   if Path(output).resolve()==Path(path.get()).resolve():raise ValueError('Choose a different output path to preserve the original')
   result.save(output,format='PNG');messagebox.showinfo('Saved','Watermarked PNG saved.')
  except (ValueError,OSError) as e:messagebox.showerror('Cannot save',str(e))
 ttk.Button(frame,text='Save watermarked copy',command=save).pack(pady=15);root.mainloop()
if __name__=='__main__':main()
