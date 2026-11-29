from pathlib import Path
import tkinter as tk
from tkinter import ttk,messagebox,filedialog
from model import Deck

def main():
 root=tk.Tk();root.title('Word Window');root.geometry('650x490');folder=Path(__file__).parent
 try:deck=Deck(folder/'words.csv',folder/'progress.json')
 except (ValueError,OSError) as e:messagebox.showerror('Cannot open deck',str(e));root.destroy();return
 frame=ttk.Frame(root,padding=30);frame.pack(fill='both',expand=True);ttk.Label(frame,text='Word Window',font=('Helvetica',26,'bold')).pack(anchor='w')
 state={'timer':None,'card':None,'back':False};word=tk.StringVar();side=tk.StringVar();count=tk.StringVar()
 ttk.Label(frame,textvariable=count).pack(anchor='w',pady=10);card=ttk.Frame(frame,padding=35);card.pack(fill='both',expand=True)
 ttk.Label(card,textvariable=side).pack();ttk.Label(card,textvariable=word,font=('Helvetica',32),wraplength=500).pack(expand=True)
 def cancel():
  if state['timer'] is not None:root.after_cancel(state['timer']);state['timer']=None
 def flip():
  cancel()
  if state['card']:state['back']=not state['back'];word.set(state['card']['back' if state['back'] else 'front']);side.set('Answer' if state['back'] else 'Prompt')
 def show():
  cancel();state['card']=deck.next();state['back']=False;count.set(f'{deck.remaining} cards remaining · {len(deck.cards)} total')
  if state['card']:side.set('Prompt');word.set(state['card']['front']);state['timer']=root.after(3500,flip)
  else:side.set('All learned');word.set('Nice work.');
 def known():
  try:deck.known();show()
  except OSError as e:messagebox.showerror('Progress not saved',str(e))
 def reset():
  if messagebox.askyesno('Start again?','Clear learned-card progress for this deck?'):
   try:deck.reset();show()
   except OSError as e:messagebox.showerror('Cannot reset',str(e))
 buttons=ttk.Frame(frame);buttons.pack(pady=12)
 for label,command in [('Flip',flip),('Practice again',show),('I know this',known),('Reset progress',reset)]:ttk.Button(buttons,text=label,command=command).pack(side='left',padx=4)
 ttk.Label(frame,text='Automatically flips after 3.5 seconds. Edit words.csv to use your own vocabulary.').pack();root.protocol('WM_DELETE_WINDOW',lambda:(cancel(),root.destroy()));show();root.mainloop()
if __name__=='__main__':main()
