from tkinter import *
from tkinter import messagebox
from dashboard import *

def login_fun():
    email=email_entry.get()
    password=pass_entry.get()
    if email == ''or password =='':
        messagebox.showwarning('empty fields Deacted',"please don't leave and field empty!")
    elif email.lower().strip() == 'admin@gmail.com' and password == '123':
        messagebox.showinfo(f'Welcome{email}','you have succesfully logged in')
        root.destroy()
    else:
        messagebox.showerror('Retry','your credentials seems to be invalid , please try again!')
        email_entry.delete(0,END)
        pass_entry.delete(0,END)

root = Tk()
root.title("welcome boss let's finish this up ")
root.config(bg='skyblue')
root.geometry('900x500')
Label(text='Email',font=('Arial',40),bg ='skyblue',fg='red').pack(pady=5)
email_entry = Entry(font=('Arial',40),width=20,fg='green')
email_entry.pack(pady=5)


Label(text='Password',font=('Arial',40),bg ='skyblue',fg='red').pack(pady=5)
pass_entry = Entry(font=('Arial',40),show='*',fg='cyan')
pass_entry.pack(pady=5)


Button(text='login',font=('Arial',40),bg ='purple',fg='red',command=login_fun).pack(pady=5)




root.mainloop()