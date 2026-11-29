from pathlib import Path
import tkinter as tk
from tkinter import ttk,messagebox
from model import Notebook,password

def main():
    root=tk.Tk();root.title('Password Notebook');root.geometry('620x430')
    try:book=Notebook(Path(__file__).with_name('accounts.json'))
    except (ValueError,OSError) as e:messagebox.showerror('Cannot open notebook',str(e));root.destroy();return
    frame=ttk.Frame(root,padding=28);frame.pack(fill='both',expand=True)
    ttk.Label(frame,text='Password Notebook',font=('Helvetica',24,'bold')).pack(anchor='w')
    ttk.Label(frame,text='Learning app · local unencrypted JSON · use test credentials only',wraplength=550).pack(anchor='w',pady=(8,18))
    site,user,secret=(tk.StringVar() for _ in range(3))
    for label,var in [('Website',site),('Username or email',user),('Password',secret)]:
        ttk.Label(frame,text=label).pack(anchor='w');ttk.Entry(frame,textvariable=var,show='*' if var is secret else '').pack(fill='x',pady=(0,8))
    status=tk.StringVar(value='Saved data stays on this computer.');buttons=ttk.Frame(frame);buttons.pack(fill='x',pady=12)
    def search():
        row=book.find(site.get())
        if row:user.set(row['username']);secret.set(row['password']);status.set('Found saved test entry.')
        else:status.set('No entry for this website.')
    def save():
        try:
            exists=book.find(site.get()) is not None
            if exists and not messagebox.askyesno('Replace entry?','Replace the saved entry for this website?'):return
            book.save(site.get(),user.get(),secret.get(),replace=exists);secret.set('');status.set('Saved locally. Password field cleared.')
        except (ValueError,OSError) as e:messagebox.showerror('Not saved',str(e))
    ttk.Button(buttons,text='Generate password',command=lambda:secret.set(password())).pack(side='left')
    ttk.Button(buttons,text='Find entry',command=search).pack(side='left',padx=8)
    ttk.Button(buttons,text='Save entry',command=save).pack(side='left')
    ttk.Label(frame,textvariable=status,wraplength=550).pack(anchor='w');root.mainloop()
if __name__=='__main__':main()
