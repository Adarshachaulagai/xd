import tkinter as tk 

def dashboard_fun():
    def exit():
        root.destroy()
        print('App closed successfully')
    root = tk.Tk()
    root.config(bg ='gray')
    tk.Label(text='WELCOME TO THE DASHBOARD', font=('Arial',56),bg='Black',fg='red').pack(pady=5)
    tk.Button(text='exit',font=('Arial',56),command=exit,bg ='cyan',fg = 'gray').pack(pady=5)
    root.mainloop()
