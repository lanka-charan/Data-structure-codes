from tkinter import *
from tkinter.filedialog import askopenfilename
def open_file():
    file=askopenfilename()
    if file :
        Text.delete("1.0",Tk.END)
        Text.insert(Tk.END,open(file).read())
a=Tk()
a.geometry("500x500")
b=Button(a,text="open",command=open_file).pack()
b.grid(row=3,column=2)
Text=Text(a)
Text.pack()
a.mainloop()
