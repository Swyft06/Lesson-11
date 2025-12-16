from tkinter import *
from tkinter.filedialog import *

root = Tk()
root.title("Memorizer")
root.geometry("600x300")

def additem():
    item = entry.get()
    list.insert(END,item)
    entry.delete(0,END)

def delitem():
    #gets the item selected
    item = list.curselection()
    if item:
        list.delete(item)

def openfile():
    #opens file
    f = askopenfile(title = "openfile")
    
    if f:
        list.delete(0,END)
        items = f.readlines()#reads each line in file
        for item in items:
            list.insert(END,item.strip())

def save():
    #saves as file
    f = asksaveasfile(defaultextension=".txt")
    if f:
        for item in list.get(0,END):
            #strip removes any extra spaces
            print(item.strip(),file=f)
        list.delete(0,END)
save_btn = Button(root,text = "SAVE",width = 15,command = save)
save_btn.pack()

add_btn = Button(root,text ="ADD",width = 15,command = additem)
add_btn.pack(pady=5)

entry = Entry(root,width = 25)
entry.pack(pady = 5)

open_btn = Button(root,text = "OPEN",width = 15,command = openfile)
open_btn.pack(side=LEFT)

delete_btn = Button(root,text="DELETE",width = 15,command = delitem)
delete_btn.pack(side=RIGHT)

frame = Frame(root)
scrollbar = Scrollbar(frame,orient="vertical")
scrollbar.pack(side=RIGHT,fill=Y)


list = Listbox(frame,width = 50,yscrollcommand = scrollbar.set)
for i in range(1,101):
    list.insert(END,"LIST"+str(i))

list.pack(side = LEFT,padx=5)
scrollbar.config(command = list.yview)
frame.pack(side=RIGHT)

root.mainloop()
