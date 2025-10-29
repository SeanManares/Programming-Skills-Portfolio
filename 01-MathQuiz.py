#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Oct  9 13:56:55 2025

@author: seanmanares
"""
import tkinter as tk 
import random         #random library for the generation of pseudo-random numbers 

#this are the global variables, with the use of global, they can be access anywhere and can be modified even inside a function
score = 0        #this is for tracking total score
q_num = 0    
attempt = 0  #this will track number oif tries per question
op = ""      #this is for operation wthere to use + or -
diff = None    #this will store the selected difficulty level
num1 = num2 = 0       #variables for the 2 numbers in the question


def main_menu():
    clear_window()                                                      #pady adds padding around the text
    tk.Label(root, text="MATH QUIZ", font=("Georgia", 26, "bold")).pack(pady=25)
    tk.Label(root, text="Choose the difficulty", font=("Arial", 20)).pack(pady=5)
                                                                                    #function is very short so i used lambda
    tk.Button(root, text="Easy (1–9)", font=("Arial", 14), fg="green", width=20, command=lambda: start_quiz(1)).pack(pady=5)
    tk.Button(root, text="Moderate (10–99)", font=("Arial", 14), fg="orange", width=20, command=lambda: start_quiz(2)).pack(pady=5)
    tk.Button(root, text="Advance (1000–9999)", font=("Arial", 14), fg="#856201", width=20, command=lambda: start_quiz(3)).pack(pady=5)
    tk.Button(root, text="Exit", font=("Arial", 14), fg="red", width=20, command=root.destroy).pack(pady=60)

def start_quiz(level):
    global score, q_num, diff
    score = 0              #this resets the scores after the quiz
    q_num = 0
    diff = level
    next_question()
   
def clear_window():               #this function removes all widget from the window
    for widget in root.winfo_children():   #winfo_children returns list of all widgets
        widget.destroy()        #this destroys widget 
        
def randomInt(level):
    if level == 1:
        return random.randint(1, 9)
    elif level == 2:
        return random.randint(10, 99)
    else:
        return random.randint(1000, 9999)

def next_question():
    global q_num, num1, num2, op, attempt
    if q_num >= 10:                #make the question number up until to 10 only
        show_results()
        return
    clear_window()       #this clears the previous widgets
    attempt = 0
    q_num += 1          #increment the question number by 1
    num1, num2 = randomInt(diff), randomInt(diff)        #this generates 2numbers randomly based on difficulty
    op = random.choice(['+', '-'])          #this picks whether + or -

    tk.Label(root, text=f"Question {q_num}/10", font=("Georgia", 20)).pack(pady=10)
    tk.Label(root, text=f"What is {num1} {op} {num2} ?", font=("Roboto", 22, "bold")).pack(pady=10)

    global answer_entry, result_label
    answer_entry = tk.Entry(root, font=("Roboto", 18), justify="center")
    answer_entry.pack(pady=10)
    answer_entry.focus()      #this automatically focus the cursor on the entry
                                                            #command associates the function to the button
    tk.Button(root, text="Submit", font=("Georgia", 20), command=check_answer).pack(pady=5)
    result_label = tk.Label(root, text="", font=("Arial", 16))
    result_label.pack(pady=10)

    # Bind Enter key
    root.bind("<Return>", lambda event: check_answer())  #if enter is clicked from the keyboard, it will also submit, making it easier to submit instead of putting the cursor in submit button

def check_answer():
    global score, attempt
    user_input = answer_entry.get()

    try:
        user_ans = int(user_input)
    except ValueError:         #handles ValueError exceptions
        result_label.config(text="Please enter a valid number.", fg="red")
        return

    correct_ans = num1 + num2 if op == '+' else num1 - num2          #this calculates the correct answer

    if user_ans == correct_ans:       
        if attempt == 0: 
            score += 10
            result_label.config(text="Correct! +10 points", fg="green")
        else:
            score += 5
            result_label.config(text="Correct (second try)! +5 points", fg="orange")
        root.after(1000, next_question)
    else:
        attempt += 1
        if attempt == 1:
            result_label.config(text="Wrong! Try again.", fg="red")
            answer_entry.delete(0, tk.END)
        else:
            result_label.config(text=f"Still wrong! Answer: {correct_ans}", fg="red")
            root.after(1500, next_question)

def show_results():     #this basically displays the result
    clear_window()
    grade = get_grade(score)
    tk.Label(root, text="The Quiz has Finished", font=("Georgia", 30, "bold")).pack(pady=30) 
    tk.Label(root, text=f"Your final score is: {score}/100", font=("Roboto", 20)).pack(pady=5)
    tk.Label(root, text=f"Grade: {grade}", font=("Georgia", 20)).pack(pady=10)
    tk.Button(root, text="Play Again", font=("Georgia", 18), command=main_menu).pack(pady=5)
    tk.Button(root, text="Exit", font=("Georgia", 18), command=root.destroy).pack(pady=5)

def get_grade(score):
    if score >= 95: return "A+"
    elif score >= 90: return "A"
    elif score >= 85: return "B+"
    elif score >= 80: return "B"
    elif score >= 70: return "C"
    elif score >= 60: return "D"
    else: return "F"

root = tk.Tk()
root.title("Math Quiz")
root.geometry("500x400")
main_menu()
root.mainloop()
