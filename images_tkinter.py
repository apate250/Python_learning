from tkinter import *
from PIL import ImageTk, Image #This lib will help us work with jpg and png

root=Tk()
root.title("Images")
root.iconbitmap("C:/Users/mical/Downloads/icon-files-ico-free-download-28.ico")
# the line above adds an icon to the window

my_img1= ImageTk.PhotoImage(Image.open("C:/Users/mical/Downloads/icon-files-ico-free-download-28.jpg"))
my_img2= ImageTk.PhotoImage(Image.open("C:/Users/mical/Pictures/Screenshots/Screenshot 2025-09-02 140740.png"))
my_img3= ImageTk.PhotoImage(Image.open("C:/Users/mical/Downloads/icon-files-ico-free-download-28.jpg"))
my_img4= ImageTk.PhotoImage(Image.open("C:/Users/mical/Pictures/Screenshots/Screenshot 2025-09-02 140740.png"))
my_img5= ImageTk.PhotoImage(Image.open("C:/Users/mical/Downloads/icon-files-ico-free-download-28.jpg"))
my_img6= ImageTk.PhotoImage(Image.open("C:/Users/mical/Pictures/Screenshots/Screenshot 2025-09-02 140740.png"))
my_img7= ImageTk.PhotoImage(Image.open("C:/Users/mical/Downloads/icon-files-ico-free-download-28.jpg"))
my_img8= ImageTk.PhotoImage(Image.open("C:/Users/mical/Pictures/Screenshots/Screenshot 2025-09-02 140740.png"))

img_list=[my_img1, my_img2, my_img3, my_img4, my_img5, my_img6, my_img7, my_img8]


label=Label(root, image=my_img1)
label.grid(row=0, column=0, columnspan=3)

def forward(image_number):
    global label
    global button_fwd
    global button_back
    if image_number == 8:
        button_fwd=Button(root, text=">>", state=DISABLED)
        button_fwd.grid(row=1, column=2)

    else:    
        label.grid_forget() #this will remove the image that is already on the window
    # because we want the image that is already up on the screen to be gone before a new image is posted otherwise it will overlapp
        label=Label(root, image=img_list[image_number-1])
        button_fwd=Button(root, text=">>", command= lambda: forward(image_number+1))
        button_back=Button(root, text="<<", command= lambda: backward(image_number-1))
        button_fwd.grid(row=1, column=2)
        label.grid(row=0, column=0, columnspan=3)
        button_back.grid(row=1, column=0)

    return

def backward(image_number):
    global label
    global button_fwd
    global button_back

    if image_number == 0:
        button_back=Button(root, text="<<", state=DISABLED)
        button_back.grid(row=1, column=0)
    
    else:    
        label.grid_forget() #this will remove the image that is already on the window
        # because we want the image that is already up on the screen to be gone before a new image is posted otherwise it will overlapp
        label=Label(root, image=img_list[image_number-1])
        button_fwd=Button(root, text=">>", command= lambda: forward(image_number+1))
        button_back=Button(root, text="<<", command= lambda: backward(image_number-1))
        button_fwd.grid(row=1, column=2)
        label.grid(row=0, column=0, columnspan=3)
        button_back.grid(row=1, column=0)
    return



button_back=Button(root, text="<<", state=DISABLED)
button_quit=Button(root, text='exit program', command=root.quit)
button_fwd=Button(root, text=">>", command= lambda: forward(2))

button_back.grid(row=1, column=0)
button_quit.grid(row=1, column=1)
button_fwd.grid(row=1, column=2)


root.mainloop()