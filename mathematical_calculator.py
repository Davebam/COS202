import tkinter as tk
root=tk.Tk(); root.title("Mathematical Calculator")
expr=tk.StringVar()
e=tk.Entry(root,textvariable=expr,font=("Arial",18),justify="right"); e.grid(row=0,column=0,columnspan=4)
def press(v):
    if v=="=":
        try: expr.set(str(eval(expr.get().replace("^","**"))))
        except: expr.set("Error")
    elif v=="C": expr.set("")
    elif v=="OFF": root.destroy()
    else: expr.set(expr.get()+v)
buttons=[
"7","8","9","/","4","5","6","*","1","2","3","-","0","%","^","+","C","=","OFF"
]
r=c=1
for b in buttons:
    tk.Button(root,text=b,width=8,height=2,command=lambda x=b:press(x)).grid(row=r,column=c)
    c+=1
    if c>3: c=0; r+=1
root.mainloop()
