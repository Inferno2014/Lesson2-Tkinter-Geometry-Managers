from tkinter import *
root = Tk()
root.title('Login App')
root.geometry('500x400')
heading = Label(text='Sign Up Here',bg = 'dodgerblue',font = ('Arial',20))
heading.pack()
name_label = Label(text='Enter your name here',bg = 'green')
name_label.pack()
name_entry = Entry(root)
name_entry.pack()
pswd_label = Label(text='Enter Your Password Here',bg = 'green')
pswd_label.pack()
pswd_entry = Entry(root,show = '*')
pswd_entry.pack()
def display_sign_up():
    name = name_entry.get()
    pswd = pswd_entry.get()
    message = 'Hello ' + name + '\n'
    message = message + 'You have successfully signed up!' + '\n'
    message = message + 'Your password that you entered so that you will not forget is: ' + pswd
    text_box.insert(END,message)
def display_login():
    text_box.delete(1.0, END)
    name = name_entry.get()
    pswd = pswd_entry.get()
    message = 'Hello ' + name + '\n'
    message = message + 'You have successfully logged in!' + '\n'
    message = message + 'Your password that you entered so that you will not forget is: ' + pswd
    text_box.insert(END,message)
btn_sign_up = Button(text='Sign Up',command=display_sign_up,bg = 'yellow')
btn_sign_up.pack()
btn_login = Button(text='Log In',command=display_login,bg = 'yellow')
btn_login.pack()
text_box = Text(root,width=34,height=6)
text_box.pack()
root.mainloop()
