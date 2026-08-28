from tkinter import * #this imports everything in python 

root = Tk() #make this the first thing, think of it like a window

myLabel1 = Label(root, text="Hello World") #everything that has a text on our window
myLabel2 = Label(root, text="my name is")

#myLabel.pack() this will resize the window and keep the text in the same [place]
myLabel1.grid(row=0, column=0) #shoving it onto the screen
myLabel2.grid(row=1, column=1)
#create an event loop, when a GUI is running it is constsntly looping
root.mainloop()


#grid system, pretty much columns and rows
