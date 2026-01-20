from tkinter import * from
tkinter import messagebox from
tkinter import filedialog from PIL
import Image,ImageTk from
colorthief import ColorThief
import os

def login():
user=username.get()
code=password.get() if
user=="x@123" and code=="2003":
root=Toplevel(screen)
root.title("color picker from image")
root.geometry("800x470+100+100")
root.configure(bg="#e4e8eb")

root.resizable(False,False)

def showimage():

global filename
filename=filedialog.askopenfilename(initialdir=os.getcwd(),
title="Select Image File",filetype=(('PNG file','*.png'),
('JPG file','*,jpg'),

('ALL file','*.txt'))) img=Image.open(filename)
img=ImageTk.PhotoImage(img)
lbl.configure(image=img,width=310,height=270)
lbl.image=img

def Findcolor():
ct=ColorThief(filename)
palette=ct.get_palette(color_count=11)

rgb1=palette[0]
rgb2=palette[1]
rgb3=palette[2]
rgb4=palette[3]
rgb5=palette[4]
rgb6=palette[5]
rgb7=palette[6]
rgb8=palette[7]
rgb9=palette[8]
rgb10=palette[9]

color1=f"#{rgb1[0]:02x}{rgb1[1]:02x}{rgb1[2]:02x}"
color2=f"#{rgb2[0]:02x}{rgb2[1]:02x}{rgb2[2]:02x}"
color3=f"#{rgb3[0]:02x}{rgb3[1]:02x}{rgb3[2]:02x}"
color4=f"#{rgb4[0]:02x}{rgb4[1]:02x}{rgb4[2]:02x}"
color5=f"#{rgb5[0]:02x}{rgb5[1]:02x}{rgb5[2]:02x}"
color6=f"#{rgb6[0]:02x}{rgb6[1]:02x}{rgb6[2]:02x}"

color7=f"#{rgb7[0]:02x}{rgb7[1]:02x}{rgb7[2]:02x}"
color8=f"#{rgb8[0]:02x}{rgb8[1]:02x}{rgb8[2]:02x}"
color9=f"#{rgb9[0]:02x}{rgb9[1]:02x}{rgb9[2]:02x}"
color10=f"#{rgb10[0]:02x}{rgb10[1]:02x}{rgb10[2]:02x}"

colors.itemconfig(id1,fill=color1)
colors.itemconfig(id2,fill=color2)
colors.itemconfig(id3,fill=color3)
colors.itemconfig(id4,fill=color4)
colors.itemconfig(id5,fill=color5)

colors2.itemconfig(id6,fill=color6)
colors2.itemconfig(id7,fill=color7)
colors2.itemconfig(id8,fill=color8)
colors2.itemconfig(id9,fill=color9)
colors2.itemconfig(id10,fill=color10)

hex1.config(text=color1)
hex2.config(text=color2)
hex3.config(text=color3)
hex4.config(text=color4)
hex5.config(text=color5)
hex6.config(text=color6)
hex7.config(text=color7)
hex8.config(text=color8)
hex9.config(text=color9) hex10.config(text=color10)

#icon
image_icon=PhotoImage(file="icon.png")
root.iconphoto(False,image_icon)

Label(root,width=120,height=10,bg="#4272f9").pack()

#frame
frame=Frame(root,width=700,height=370,bg="#fff")
frame.place(x=50,y=50)

logo=PhotoImage(file="logo.png")
Label(frame,image=logo,bg="#fff").place(x=10,y=10)
Label(frame,text="Color Finder",font="arial 25
bold",bg="white").place(x=100,y=20)

#color1
colors=Canvas(frame,bg="#7FFFD4",width=150,height=265,bd=0)
colors.place(x=20,y=90)

id1 = colors.create_rectangle((10,10,50,50),fill="#b8255f")
id2=colors.create_rectangle((10,50,50,100),fill="#db4035")
id3=colors.create_rectangle((10,100,50,150),fill="#ff9933")

id4=colors.create_rectangle((10,150,50,200),fill="#fad000")
id5=colors.create_rectangle((10,200,50,250),fill="#afb83b")

hex1=Label(colors,text="#b8255f",fg="#000",font="arial
12 bold",bg="white") hex1.place(x=60,y=15)

hex2=Label(colors,text="#db4035",fg="#000",font="arial
12 bold",bg="white") hex2.place(x=60,y=65)

hex3=Label(colors,text="#ff9933",fg="#000",font="arial
12 bold",bg="white") hex3.place(x=60,y=115)

hex4=Label(colors,text="#fad000",fg="#000",font="arial
12 bold",bg="white") hex4.place(x=60,y=165)

hex5=Label(colors,text="#afb83b",fg="#000",font="arial
12 bold",bg="white") hex5.place(x=60,y=215)

#color2
colors2=Canvas(frame,bg="#778899",width=150,height=265,bd=0)
colors2.place(x=180,y=90)

id6=colors2.create_rectangle((10,10,50,50),fill="#7ecc49")
id7=colors2.create_rectangle((10,50,50,100),fill="#299438")
id8=colors2.create_rectangle((10,100,50,150),fill="#6accbc")
id9=colors2.create_rectangle((10,150,50,200),fill="#158fad")
id10=colors2.create_rectangle((10,200,50,250),fill="#14aaf5")

hex6=Label(colors2,text="#7ecc49",fg="#000",font="arial
12 bold",bg="white") hex6.place(x=60,y=15)

hex7=Label(colors2,text="#299438",fg="#000",font="arial
12 bold",bg="white") hex7.place(x=60,y=65)

hex8=Label(colors2,text="#6accbc",fg="#000",font="arial
12 bold",bg="white") hex8.place(x=60,y=115)

hex9=Label(colors2,text="#158fad",fg="#000",font="arial
12 bold",bg="white") hex9.place(x=60,y=165)

hex10=Label(colors2,text="#14aaf5",fg="#000",font="arial
12 bold",bg="white") hex10.place(x=60,y=215)

# create frame to select and get input of image

selectimage=Frame(frame,width=340,height=350,bg="#d6dee5")
selectimage.place(x=350,y=10)
f=Frame(selectimage,bd=3,bg="black",width=320,height=280,relief=GROO
VE) f.place(x=0,y=10)

lbl=Label(f,bg="black")
lbl.place(x=0,y=0)

Button(selectimage,text="select image",width=12,height=1,font="arial 14
bold",command=showimage).place(x=10,y=300)

Button(selectimage,text="Find colors",width=12,height=1,font="arial 14
bold",command=Findcolor).place(x=176,y=300)

#all alerts,when someone try to enter wrong username and password

elif user=="" and code=="":
message.showerror("Invalid","please enter username and
password") elif user=="": message.showerror("Invalid","The
username field is required") elif code=="":
message.showerror("Invalid","The password field is required")
elif user!="x@123" and code!="2003":
message.showerror("Invalid","invalid username and password")
elif user!="x@123":
message.showerror("Invalid","please enter a valid username")
elif code!="2003":
message.showerror("Invalid","please enter a valid password")

def main_screen():
global screen global
username global
password
screen=Tk()

screen.geometry("1280x720+150+80")
screen.configure(bg="#2F4F4F")

#icon
image_icon=PhotoImage(file="m.png")
screen.iconphoto(False,image_icon)
screen.title("Login system")

lblTitle=Label(text="Login
system",font=("arial",50,'bold'),fg="black",bg="#d7dae2")
lblTitle.pack(pady=50)

bordercolor=Frame(screen,bg="black",width=800,height=400)
bordercolor.pack()

mainframe=Frame(bordercolor,bg="#A9A9A9",width=800,height=400)
mainframe.pack(padx=20,pady=20)
Label(mainframe,text="username",font=("arial",30,"bold"),bg="#d7dae2").plac
e (x=100,y=50)

Label(mainframe,text="password",font=("arial",30,"bold"),bg="#d7dae2").place
( x=100,y=150)

username=StringVar()
password=StringVar()

entry_username=Entry(mainframe,textvariable=username,width=12,bd=2,font=
("arial",30))
entry_username.place(x=400,y=50)

entry_password=Entry(mainframe,textvariable=password,width=12,bd=2,font=(
"arial",30),show="*")
entry_password.place(x=400,y=150)

def reset():
entry_username.delete(0,END)
entry_password.delete(0,END)

Button(mainframe,text="Login",height="2",width=23,bg="#ed3833",fg="white",
bd=0,command=login).place(x=100,y=250)

Button(mainframe,text="Reset",height="2",width=23,bg="#1089ff",fg="white",
b d=0,command=reset).place(x=300,y=250)
Button(mainframe,text="Exit",height="2",width=23,bg="#00bd56",fg="white",b
d=0,command=screen.destroy).place(x=500,y=250)

screen.mainloop() main_screen()# Python-Color-Picker-from-Image-GUI
This Python program is a simple GUI application built using the Tkinter library. It includes a color picker that allows users to select colors directly from an image. Such an application is useful for tasks like graphic design, image editing, and color analysis, where accurate color selection from images is required.
