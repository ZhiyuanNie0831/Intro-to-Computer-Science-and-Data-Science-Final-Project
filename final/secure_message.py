from tkinter import *
from tkinter import messagebox


shared_key = "ICDS2023Fall"



# Original key list for substitution cipher
original_key = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
# Shift value for substitution cipher
shift = 3
# Generate the substitution key
substitution_key = original_key[shift:] + original_key[:shift]

def encrypt():
    password = code.get()
    if password == "":
        messagebox.showerror("Encryption", "Please Input Password")
    else:
        if password != shared_key:
            messagebox.showerror("Encryption", "Wrong Password, Try Again!")
        else:
            screen1 = Toplevel(screen)
            screen1.title("Encryption")
            screen1.geometry("400x200")
            screen1.configure(bg="#ed3833")

            message = text1.get(1.0, END)
            encrypted_message = encrypt_helper(message)
        
            Label(screen1, text="ENCRYPTED MESSAGE is: ", font="arial", fg="black", bg="#ed3833").place(x=10, y=0)
            text2 = Text(screen1, font="Robote 10", bg="white", relief=GROOVE, wrap=WORD, bd=0)
            text2.place(x=10, y=40, width=380, height=150)

            text2.insert(END, encrypted_message)
        
def decrypt():
    password = code.get()
    if password == "":
        messagebox.showerror("Decryption", "Please Input Password")
    else:
        if password != shared_key:
            messagebox.showerror("Decryption", "Wrong Password, Try Again!")
        else:
            screen2 = Toplevel(screen)
            screen2.title("Decryption")
            screen2.geometry("400x200")
            screen2.configure(bg="#00bd56")

            message = text1.get(1.0, END)
            decrypted_message = decrypt_helper(message)
        
            Label(screen2, text="DECRYPTED MESSAGE is: ", font="arial", fg="black", bg="#00bd56").place(x=10, y=0)
            text2 = Text(screen2, font="Robote 10", bg="white", relief=GROOVE, wrap=WORD, bd=0)
            text2.place(x=10, y=40, width=380, height=150)

            text2.insert(END, decrypted_message)


def encrypt_helper(message):
    encrypted_message = ''
    for char in message:
        if char in original_key:
            index = original_key.index(char)
            encrypted_message += substitution_key[index]
        else:
            encrypted_message += char
    return encrypted_message

def decrypt_helper(message):
    decrypted_message = ''
    for char in message:
        if char in substitution_key:
            index = substitution_key.index(char)
            decrypted_message += original_key[index]
        else:
            decrypted_message += char
    return decrypted_message



def main_screen():
    global screen
    global code
    global text1

    screen = Tk()
    screen.geometry("375x398")
    screen.title("Encryption and Decryption")

    def clear():
        code.set("")
        text1.delete(1.0, END)

    Label(text="Enter text for encryption and decryption", fg="black", font=("calbri", 13)).place(x=10, y=10)
    text1 = Text(font="Robote 20", bg="white", relief=GROOVE, wrap=WORD, bd=0)
    text1.place(x=10, y=50, width=355, height=100)

    Label(text="Enter key for encryption and decryption", fg="black", font=("calbri", 13)).place(x=10, y=170)

    code = StringVar()
    Entry(textvariable=code, width=19, bd=0, font=("arial", 25), show="*").place(x=10, y=200)

    Button(text="Encrypt", height="2", width=49, bg="dodgerblue2", fg="black", bd=0, command=encrypt).place(x=10, y=250)
    Button(text="Decrypt", height="2", width=49, bg="chartreuse3", fg="black", bd=0, command=decrypt).place(x=10, y=300)
    Button(text="Clear", height="2", width=49, bg="firebrick3", fg="black", bd=0, command=clear).place(x=10, y=350)

    screen.mainloop()

if __name__ == '__main__':
    main_screen()