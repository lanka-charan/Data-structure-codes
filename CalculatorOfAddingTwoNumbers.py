from tkinter import*
a=Tk()
a.geometry("500x500")
L1=Label(a,text="Enter 1st Number")
L1.grid(row=0,column=0)
e1=Entry(a)
e1.grid(row=0,column=1)
L2=Label(a,text="Enter 2nd Number")
L2.grid(row=1,column=0)
e2=Entry(a)
e2.grid(row=1,column=1)
L3=Label(a,text="SUM")
L3.grid(row=3,column=1)
e3=Entry(a)
e3.grid(row=3,column=2)
def clicked():
    res=int(e1.get())+int(e2.get())
    e3.delete(0, END)     
    e3.insert(0, str(res))
b=Button(a,text="Click Me",command=clicked)
b.grid(row=2,column=2)
a.mainloop()


