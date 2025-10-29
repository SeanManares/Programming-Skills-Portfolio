#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Oct 24 18:48:33 2025

@author: seanmanares
"""

import tkinter as tk                         
import random       #this is for selecting random jokes

root = tk.Tk()                           
root.title("Alexa tell a Joke")       
root.geometry("500x400")

tk.Label(root, text="Type 'Alexa tell me a Joke' and press Enter", font=("Georgia", 16)).pack(pady=20)  

current_joke = None   #initialize variable for current joke

def load_jokes():      # this load the jokes from thefile
    jokes_list = []  #this initalizes empty list for jokes
    try:                                #"r" is for reading only
        with open("randomJokes.txt", "r", encoding="utf-8") as joke:  #open file in same folder
            for line in joke:             
                if "?" in line:             #this only process lines with question marks
                    setup, punchline = line.strip().split("?", 1) #this split into setup and punchline
                    jokes_list.append((setup + "?", punchline))  #this adds tuple to jokes list
    except FileNotFoundError:              
        return [("Error", "randomJokes.txt not found!")]  
    return jokes_list  #this return list of loaded jokes

def show_punchline():    #this shows the punchline
    if current_joke:      #check if there is a current joke
        punchline_label.config(text=current_joke[1])   #thisdisplay punchline
        punchline_button.config(state="disabled")  #disable button after click

def get_joke():        
    global current_joke        
    current_joke = random.choice(jokes)  #this picks a random joke
    setup_label.config(text=current_joke[0])     #this shows curent joke
    punchline_label.config(text="")    #this clears the previous punchline
    punchline_button.config(state="normal")  #this enables the punchline

def process_input(event=None):        #this will trigger when the user press enter
    text = user_entry.get().strip().lower()       #this get user input making it small case and taking only the needed words
    user_entry.delete(0, tk.END) #this clears the entry field
    if text == "alexa tell me a joke":   
        get_joke()                        
    else:                             
        setup_label.config(text="Type 'Alexa tell me a Joke' and press Enter") 
        punchline_label.config(text="")   #this clears the punchline
        punchline_button.config(state="disabled")                 

user_entry = tk.Entry(root, width=40, font=("Georgia", 14))   
user_entry.pack(pady=5)         
user_entry.bind("<Return>", process_input) #this will run the process input function when the return is pressed on keyboard

setup_label = tk.Label(root, text="", wraplength=550, font=("Georgia", 14))
setup_label.pack(pady=10)      

punchline_label = tk.Label(root, text="", wraplength=550, font=("Georgia", 14, "bold"))  
punchline_label.pack(pady=5)            

punchline_button = tk.Button(root, text="Show Punchline", command=show_punchline, state="disabled")  
punchline_button.pack(pady=5)     

tk.Button(root, text="Quit", command=root.destroy).pack(pady=5)     #this is for quitting the program

jokes = load_jokes() #this loads all jokes from the file

root.mainloop()                       
