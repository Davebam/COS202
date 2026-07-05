import tkinter as tk
from tkinter import messagebox

GRADE_POINTS=[(70,5,'A'),(60,4,'B'),(50,3,'C'),(45,2,'D'),(40,1,'E'),(0,0,'F')]

root=tk.Tk()
root.title("Personal Pocket CGPA Calculator")
root.geometry("700x650")

tk.Label(root,text="Personal Pocket CGPA Calculator",font=("Arial",16,"bold")).pack(pady=10)
top=tk.Frame(root); top.pack()
tk.Label(top,text="Student Name").grid(row=0,column=0)
name=tk.Entry(top,width=30); name.grid(row=0,column=1)
tk.Label(top,text="Number of Courses").grid(row=1,column=0)
num=tk.Entry(top,width=10); num.grid(row=1,column=1,sticky="w")
frame=tk.Frame(root); frame.pack(pady=10)
rows=[]

def build():
    for w in frame.winfo_children(): w.destroy()
    rows.clear()
    try:n=int(num.get())
    except:
        messagebox.showerror("Error","Enter a valid number of courses"); return
    headers=["Code","Unit","Score"]
    for c,h in enumerate(headers):
        tk.Label(frame,text=h,font=("Arial",10,"bold")).grid(row=0,column=c)
    for i in range(n):
        e1=tk.Entry(frame,width=15); e2=tk.Entry(frame,width=8); e3=tk.Entry(frame,width=8)
        e1.grid(row=i+1,column=0); e2.grid(row=i+1,column=1); e3.grid(row=i+1,column=2)
        rows.append((e1,e2,e3))

def calc():
    try:
        tu=tgp=0
        out=[]
        for code,unit,score in rows:
            u=int(unit.get()); s=float(score.get())
            for m,p,g in GRADE_POINTS:
                if s>=m:
                    grade=g; gp=p; break
            tu+=u; tgp+=u*gp
            out.append(f"{code.get()}: {grade}")
        cgpa=tgp/tu
        messagebox.showinfo("Result",f"Student: {name.get()}\nGrades:\n"+"\n".join(out)+f"\n\nCGPA: {cgpa:.2f}")
    except Exception:
        messagebox.showerror("Error","Please complete all fields correctly.")

btn=tk.Frame(root); btn.pack(pady=10)
tk.Button(btn,text="Generate Fields",command=build).grid(row=0,column=0,padx=5)
tk.Button(btn,text="Calculate CGPA",command=calc).grid(row=0,column=1,padx=5)
tk.Button(btn,text="Clear",command=lambda:[name.delete(0,'end'),num.delete(0,'end'),build()]).grid(row=0,column=2,padx=5)
tk.Button(btn,text="Exit",command=root.destroy).grid(row=0,column=3,padx=5)
root.mainloop()
