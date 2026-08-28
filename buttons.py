from tkinter import * #this imports everything in python 

root = Tk() #make this the first thing, think of it like a window

myLabel1 = Label(root, text="Hello World") #everything that has a text on our window
myLabel2 = Label(root, text="my name is")

#myLabel.pack() this will resize the window and keep the text in the same [place]
#myLabel1.grid(row=0, column=0) #shoving it onto the screen
#myLabel2.grid(row=1, column=1) #even if we put column 5, why? because its rlative, there is nopthing in colume, 1 2 3 4, tkinter just ignores it
#create an event loop, when a GUI is running it is constsntly looping
def myClick():
    clicklabel=Label(root, text="look i clicked!")
    clicklabel.pack()
    a=10
    b=20
    c=a+b
    c=Label(root, text=c)
    c.pack()


myButton = Button(root, text="Click me!", padx=50, pady=50, command=myClick, fg="blue")
myButton.pack()

#grid system, pretty much columns and rows
root.mainloop()