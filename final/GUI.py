#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Apr 30 13:36:58 2021

@author: bing
"""

# import all the required  modules
import threading
import select



from tkinter import *
from tkinter import font
from tkinter import ttk
from tkinter import messagebox
from chat_utils import *
import json
import pickle
from secure_message import *

# GUI class for the chat
class GUI:
    # constructor method
    def __init__(self, send, recv, sm, s):
        # chat window which is currently hidden
        self.Window = Tk()
        self.Window.withdraw()
        self.send = send
        self.recv = recv
        self.sm = sm
        self.socket = s
        self.my_msg = ""
        self.system_msg = ""


        
    def login(self):
        # login window
        self.login = Toplevel()
        # set the title
        self.login.title("Login")
        self.login.resizable(width = False, 
                             height = False)
        self.login.configure(width = 400,
                             height = 300)
        # create a Label
        self.pls = Label(self.login, 
                       text = "Please log in",
                       justify = CENTER, 
                       font = "Helvetica 22 bold")
          
        self.pls.place(relheight = 0.15,
                       relx = 0.18, 
                       rely = 0.10)
        # create a Label
        self.username_label = Label(self.login,
                                    text = "User ID: ",
                                    font = "Helvetica 16")
        self.username_label.place(relheight = 0.1,
                                    relx = 0.1,
                                    rely = 0.4)
        self.password_label = Label(self.login,
                                    text = "Password: ",
                                    font = "Helvetica 15")
        self.password_label.place(relheight = 0.2,
                                    relx = 0.1,
                                    rely = 0.57)
          
        # create a entry box for 
        # tyoing the message        
        self.user_name = StringVar()
        self.entry_user_name = Entry(self.login,
                                        textvariable=self.user_name,
                                        font = "Helvetica 14")
        self.entry_user_name.place(relwidth = 0.4,
                                    relheight = 0.12,
                                    relx = 0.35,
                                    rely = 0.4)
        self.user_password = StringVar()
        self.entry_password = Entry(self.login,
                                        textvariable=self.user_password,
                                        font = "Helvetica 14",show = "*")
        self.entry_password.place(relwidth = 0.4,
                                    relheight = 0.12,
                                    relx = 0.35,
                                    rely = 0.6)

        self.button_signup = Button(self.login,
                                    text = "Sign up",
                                    font = "Helvetica 14",
                                    command = self.user_signup)
        self.button_signup.place(relwidth = 0.2,
                                    relheight = 0.12,
                                    relx = 0.1,
                                    rely = 0.8)
        self.button_login = Button(self.login,
                                    text = "Login",
                                    font = "Helvetica 14",
                                    command = self.user_login)
        self.button_login.place(relwidth = 0.2,
                                    relheight = 0.12,
                                    relx = 0.7,
                                    rely = 0.8)
        # set the focus of the curser
        self.entry_user_name.focus()
        self.login.bind('<Return>', self.user_login)
        self.Window.mainloop()

    def user_signup(self):
        def signup():
            new_password = self.new_pwd.get()
            confirm_password = self.confirm_pwd.get()
            new_user_name = self.new_name.get()
            with open('user.pickle','rb') as user_file:
                try:
                    user_dict = pickle.load(user_file)
                    if new_password != confirm_password:
                        messagebox.showerror("Error", "Password does not match, please confirm your password. ")
                    elif new_user_name in user_dict:
                        messagebox.showerror("Error", "Username already exists.")
                    else:
                        user_dict[new_user_name] = new_password
                        with open('user.pickle','wb') as user_file:
                            pickle.dump(user_dict, user_file)
                        messagebox.showinfo("Success", "Registration successful")
                        self.window_signup.destroy()  
                        
                except EOFError:
                    user_dict = {}
                    user_dict[new_user_name] = new_password

                    with open('user.pickle','wb') as user_file:
                        pickle.dump(user_dict, user_file)
                    messagebox.showinfo("Success", "You Have been registered successfully")
                    self.window_signup.destroy()

        self.window_signup = Toplevel()
        self.window_signup.title("Register")
        self.window_signup.resizable(width = False,
                                        height = False)
        self.window_signup.configure(width = 400,
                                        height = 300)
        
        self.new_name_label = Label(self.window_signup,
                                    text = "User ID: ",
                                    font = "Helvetica 16")
        self.new_name_label.place(relheight = 0.2,
                                    relx = 0.1,
                                    rely = 0.15)
        
        self.new_pwd_label = Label(self.window_signup,
                                    text = "Password: ",
                                    font = "Helvetica 16")
        self.new_pwd_label.place(relheight = 0.2,
                                    relx = 0.1,
                                    rely = 0.35)
        
        self.confirm_pwd_label = Label(self.window_signup,
                                    text = "Confirm Pwd: ",
                                    font = "Helvetica 14")
        self.confirm_pwd_label.place(relheight = 0.2,
                                    relx = 0.1,
                                    rely = 0.55)
        
        self.new_name = StringVar()
        self.entry_new_name = Entry(self.window_signup,
                                        textvariable=self.new_name,
                                        font = "Helvetica 14")
        self.entry_new_name.place(relwidth = 0.4,
                                    relheight = 0.12,
                                    relx = 0.5,
                                    rely = 0.2)
        
        self.new_pwd = StringVar()
        self.entry_new_pwd = Entry(self.window_signup,
                                        textvariable=self.new_pwd,
                                        font = "Helvetica 14")
        
        self.entry_new_pwd.place(relwidth = 0.4,
                                    relheight = 0.12,
                                    relx = 0.5,
                                    rely = 0.4)
        
        self.confirm_pwd = StringVar()
        self.entry_confirm_pwd = Entry(self.window_signup,
                                        textvariable=self.confirm_pwd,
                                        font = "Helvetica 14",show = "*")
        self.entry_confirm_pwd.place(relwidth = 0.4,
                                    relheight = 0.12,
                                    relx = 0.5,
                                    rely = 0.6)
        
        self.button_confirm_signup = Button(self.window_signup,
                                            text = "Register",
                                            font = "Helvetica 14",
                                            command = signup)
        self.button_confirm_signup.place(relwidth = 0.35,
                                            relheight = 0.12,
                                            relx = 0.3,
                                            rely = 0.8)
        self.window_signup.mainloop()    

    def user_login(self):
        self.name = self.user_name.get()
        self.password = self.user_password.get()
        try:
            with open('user.pickle','rb') as self.user_file:
                    self.user_dict = pickle.load(self.user_file)
        except FileNotFoundError:
            with open('user.pickle','wb') as self.user_file:
                self.user_dict = {}
                pickle.dump(self.user_dict, self.user_file)
        if self.name in self.user_dict:
            if self.password == self.user_dict[self.name]:
                messagebox.showinfo(title='Welcome', message = 'Start chatting! '+self.name)
                messagebox.showinfo(title='Password', message = 'Your encrypt/decrypt password is '+ shared_key)
                self.login.destroy()
                self.goAhead(self.name)
                #self.sendButton('who')
            else:
                messagebox.showerror("Error", "Password is wrong")
        else:
            self.is_sign_up = messagebox.askyesno("Welcome", "You have not signed up yet.")
            if self.is_sign_up:
                self.user_signup()
                
                
        
    def goAhead(self, name):
        if len(name) > 0:
            msg = json.dumps({"action":"login", "name": name})
            self.send(msg)
            response = json.loads(self.recv())
            if response["status"] == 'ok':
                self.login.destroy()
                self.sm.set_state(S_LOGGEDIN)
                self.sm.set_myname(name)
                self.layout(name)
                self.textCons.config(state = NORMAL)
                #self.textCons.insert(END, "hello" +"\n\n")   
                self.textCons.insert(END, menu +"\n\n")      
                self.textCons.config(state = DISABLED)
                self.textCons.see(END)
                # while True:
                #     self.proc()
        # the thread to receive messages
            process = threading.Thread(target=self.proc)
            process.daemon = True
            process.start()
  
    # The main layout of the chat
    def layout(self,name):
        
        self.name = name
        # to show chat window
        self.Window.deiconify()
        self.Window.title("CHATROOM")
        self.Window.resizable(width = False,
                              height = False)
        self.Window.configure(width = 470,
                              height = 550,
                              bg = "#17202A")
        self.labelHead = Label(self.Window,
                             bg = "#17202A", 
                              fg = "#EAECEE",
                              text = str("Hi, " + self.name + "! your password is " + shared_key),
                               font = "Helvetica 13 bold",
                               pady = 5)
          
        self.labelHead.place(relwidth = 1)
        self.line = Label(self.Window,
                          width = 450,
                          bg = "#ABB2B9")
          
        self.line.place(relwidth = 1,
                        rely = 0.07,
                        relheight = 0.012)
          
        self.textCons = Text(self.Window,
                             width = 20, 
                             height = 2,
                             bg = "#17202A",
                             fg = "#EAECEE",
                             font = "Helvetica 14", 
                             padx = 5,
                             pady = 5)
          
        self.textCons.place(relheight = 0.745,
                            relwidth = 1, 
                            rely = 0.08)
        

        '''
        self.emoji = Label(self.Window,
                             width = 20, 
                             height = 2,
                             bg = "#17202A",
                             fg = "#EAECEE",
                              
                             padx = 5,
                             pady = 5)
          
        self.emoji.place(relheight = 0.745,
                            relwidth = 1, 
                            rely = 0.08)

        '''
          
        self.labelBottom = Label(self.Window,
                                 bg = "#ABB2B9",
                                 height = 80)
          
        self.labelBottom.place(relwidth = 1,
                               rely = 0.825)
          
        self.entryMsg = Entry(self.labelBottom,
                              bg = "#2C3E50",
                              fg = "#EAECEE",
                              font = "Helvetica 13")
          
        # place the given widget
        # into the gui window
        self.entryMsg.place(relwidth = 0.74,
                            relheight = 0.06,
                            rely = 0.008,
                            relx = 0.011)
          
        self.entryMsg.focus()
          
        # create a Send Button
        self.buttonMsg = Button(self.labelBottom,
                                text = "Send",
                                font = "Helvetica 10 bold", 
                                width = 20,
                                bg = "#ABB2B9",
                                command = lambda : self.sendButton(self.entryMsg.get()))
          
        self.buttonMsg.place(relx = 0.77,
                             rely = 0.008,
                             relheight = 0.06, 
                             relwidth = 0.22)
          
        self.textCons.config(cursor = "arrow")
          
        # create a scroll bar
        scrollbar = Scrollbar(self.textCons)
          
        # place the scroll bar 
        # into the gui window
        scrollbar.place(relheight = 1,
                        relx = 0.974)
          
        scrollbar.config(command = self.textCons.yview)
          
        self.textCons.config(state = DISABLED)
  
    # function to basically start the thread for sending messages
    def sendButton(self, msg):
        self.textCons.config(state = DISABLED)
        self.my_msg = msg
        # print(msg)
        self.entryMsg.delete(0, END)

    def proc(self):
        # print(self.msg)
        while True:
            read, write, error = select.select([self.socket], [], [], 0)
            peer_msg = []
            # print(self.msg)
            if self.socket in read:
                peer_msg = self.recv()
            if len(self.my_msg) > 0 or len(peer_msg) > 0:
                # print(self.system_msg)
                self.system_msg += self.sm.proc(self.my_msg, peer_msg)
                self.my_msg = ""

                
                self.textCons.config(state = NORMAL)
                self.textCons.insert(END, self.system_msg +"\n\n")      
                self.textCons.config(state = DISABLED)
                self.textCons.see(END)
                


                self.system_msg = ""

    def run(self):
        self.login()
# create a GUI class object
if __name__ == "__main__": 
    g = GUI()
    