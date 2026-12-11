import tkinter as tk
from tkinter import ttk, messagebox

class CrossingGame:
    def __init__(self,root):
        self.root=root;root.title("Stream-Stone Crossing Game");root.geometry("800x620");root.minsize(650,520)
        ttk.Label(root,text="Stream-Stone Crossing Game",font=("Segoe UI",18,"bold")).pack(pady=(12,2))
        ttk.Label(root,text="Guide the hiker across the stream by stepping only on stable stones.").pack()
        self.canvas=tk.Canvas(root,bg="#e8f1ee",highlightthickness=1,highlightbackground="#cbd5ce")
        self.canvas.pack(fill="both",expand=True,padx=14,pady=8)
        row=ttk.Frame(root,padding=8);row.pack()
        ttk.Button(row,text="←",command=lambda:self.move(-1,0)).grid(row=0,column=0,padx=3)
        ttk.Button(row,text="↑",command=lambda:self.move(0,-1)).grid(row=0,column=1,padx=3)
        ttk.Button(row,text="↓",command=lambda:self.move(0,1)).grid(row=0,column=2,padx=3)
        ttk.Button(row,text="→",command=lambda:self.move(1,0)).grid(row=0,column=3,padx=3)
        ttk.Button(row,text="Retry",command=self.reset).grid(row=0,column=4,padx=12)
        self.status=ttk.Label(root,text="Start at the left bank and reach the right bank.",font=("Segoe UI",10,"bold"))
        self.status.pack(pady=(0,12))
        self.stones={(1,0),(2,1),(3,0),(4,1),(5,0),(1,2),(2,2),(4,2),(5,2)}
        self.player=(0,1);self.errors=0;self.draw()
        self.canvas.bind("<Configure>",lambda e:self.draw())
        root.bind("<Left>",lambda e:self.move(-1,0));root.bind("<Right>",lambda e:self.move(1,0))
        root.bind("<Up>",lambda e:self.move(0,-1));root.bind("<Down>",lambda e:self.move(0,1))

    def move(self,dx,dy):
        if self.player[0]>=6:return
        nxt=(self.player[0]+dx,self.player[1]+dy)
        if not (0<=nxt[0]<=6 and 0<=nxt[1]<=2):return
        if nxt[0] not in (0,6) and nxt not in self.stones:
            self.errors+=1;self.status.config(text=f"Unstable water step! Errors: {self.errors}. Try another stone.")
        else:
            self.player=nxt
            if nxt[0]==6:self.status.config(text=f"Crossing complete! Errors: {self.errors}.")
            else:self.status.config(text=f"Good step. Errors: {self.errors}.")
        self.draw()

    def reset(self):
        self.player=(0,1);self.errors=0;self.status.config(text="Try again: reach the right bank using stable stones.");self.draw()

    def draw(self):
        c=self.canvas;c.delete("all");w=max(c.winfo_width(),400);h=max(c.winfo_height(),300)
        c.create_rectangle(w*.06,h*.18,w*.94,h*.82,fill="#8ec8d0",outline="")
        c.create_rectangle(w*.03,h*.12,w*.13,h*.88,fill="#83a77a",outline="")
        c.create_rectangle(w*.87,h*.12,w*.97,h*.88,fill="#83a77a",outline="")
        cols,rows=7,3;cw=w*.78/cols;rh=h*.52/rows;x0=w*.14;y0=h*.24
        for r in range(rows):
            for col in range(cols):
                x=x0+(col+.5)*cw;y=y0+(r+.5)*rh
                if col in (0,6):fill="#8caa7d"
                elif (col,r) in self.stones:fill="#8b9690"
                else:fill="#66aeb9"
                c.create_oval(x-23,y-18,x+23,y+18,fill=fill,outline="#526c68",width=2)
                if col not in (0,6) and (col,r) in self.stones:c.create_oval(x-9,y-5,x-2,y+1,fill="#cbd2ce",outline="")
        px=x0+(self.player[0]+.5)*cw;py=y0+(self.player[1]+.5)*rh
        c.create_oval(px-14,py-14,px+14,py+14,fill="#f4c542",outline="#604b18",width=2)
        c.create_text(px,py,text="●",fill="#684f17",font=("Segoe UI",12,"bold"))
        c.create_text(w*.08,h*.08,text="START",fill="#315c39",font=("Segoe UI",9,"bold"))
        c.create_text(w*.92,h*.08,text="FINISH",fill="#315c39",font=("Segoe UI",9,"bold"))

if __name__=="__main__":
    root=tk.Tk();CrossingGame(root);root.mainloop()
