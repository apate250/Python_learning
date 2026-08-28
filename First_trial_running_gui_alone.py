from tkinter import *
root=Tk()



    
Title_label=Label(root, text="CNC Feed Rate Calculator").grid(row=0, column=0)
spin_spd=Entry(root)
spin_spd.grid(row=1, column=1)
Num_tht=Entry(root).grid(row=2, column=1)
Fd_per_tht=Entry(root).grid(row=3, column=1)

spin_spd_bu=Label(root, text="Enter spindle speed (RPM)").grid(row=1, column=0)

Num_tht_bu=Label(root, text="Enter number of teeth").grid(row=2, column=0)

Fed_per_tht_bu=Label(root, text="Feed per tooth (mm)").grid(row=3, column=0)

def math_Calc():
    Fd_rt=float(spin_spd.get())*float(Num_tht.get())*float(Fed_per_tht.get())
    Answer=Label(root, text=Fd_rt).grid(row=5, column=2)
    
myButton=Button(root, text="Calculate Feed Rate", command=math_Calc).grid(row=4, column=2)















root.mainloop()