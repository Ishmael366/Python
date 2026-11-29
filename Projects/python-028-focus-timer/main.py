import tkinter as tk,time,math
from tkinter import ttk
from model import Timer
def main():
 root=tk.Tk();root.title('Focus Timer');frame=ttk.Frame(root,padding=35);frame.pack();timer=Timer();phase=tk.StringVar(value='Work');clock=tk.StringVar(value='25:00');cycles=tk.StringVar(value='Completed sessions: 0');ttk.Label(frame,textvariable=phase,font=('Arial',20)).pack();ttk.Label(frame,textvariable=clock,font=('Arial',48)).pack(pady=12);ttk.Label(frame,textvariable=cycles).pack();bar=ttk.Frame(frame);bar.pack(pady=18);ttk.Button(bar,text='Start / resume',command=timer.start).pack(side='left',padx=4);ttk.Button(bar,text='Pause',command=timer.pause).pack(side='left',padx=4);ttk.Button(bar,text='Reset',command=timer.reset).pack(side='left',padx=4);last=[time.monotonic()]
 def tick():
  now=time.monotonic();timer.advance(now-last[0]);last[0]=now;remaining=math.ceil(timer.remaining);clock.set(f'{remaining//60:02}:{remaining%60:02}');phase.set(timer.phase);cycles.set(f'Completed sessions: {timer.completed}');root.after(200,tick)
 tick();root.mainloop()
if __name__=='__main__':main()
