#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Oct 25 10:37:27 2025

@author: seanmanares
"""
from tkinter import *

root = Tk()  # create main window
root.title("03-Student Manager")  
root.geometry("900x500")  
root.config(bg="white")  


Label(root, text="Student Manager", font=("Arial", 18, "bold"), bg="white").pack(pady=15)

button_frame = Frame(root, bg="white")  #this acts as the container for the top buttons
button_frame.pack(pady=5)

def data():
    students = []  #this is where stiudents data willbe stored
    with open("studentMarks.txt", "r") as f:
        lines = f.readlines()[1:]  #this skips the number of students
        for line in lines:
            data = line.strip().split(",")  #the data is split by comma
            if len(data) == 6:  
                num, name = data[0], data[1]
                c1, c2, c3, exam = map(int, data[2:])  #this converts the scores to integers
                coursework = c1 + c2 + c3  # total coursework out of 60
                total = coursework + exam  
                percent = (total / 160) * 100  
                
                # assign grade based on percentage
                if percent >= 70:
                    grade = "A"
                elif percent >= 60:
                    grade = "B"
                elif percent >= 50:
                    grade = "C"
                elif percent >= 40:
                    grade = "D"
                else:
                    grade = "F"
                #this stores the student data in a dictionary
                students.append({"num": num, "name": name, "coursework": coursework,"exam": exam,"percent": percent,"grade": grade})
    return students

def display(text):
    text_box.config(state=NORMAL)  #this enables text box
    text_box.delete("1.0", END)  #clear previous text
    text_box.insert(END, text)  
    text_box.config(state=DISABLED)  #this disable editing again


def view_all():
    if not students:
        display("No student data available.")
        return
    output = ""  # prepare output text
    total_percent = 0  # track total percentage for averaging
    
    for s in students:
        # format each student's details
        output += f"Name: {s['name']}\n"
        output += f"Number: {s['num']}\n"
        output += f"Coursework Total: {s['coursework']}/60\n"
        output += f"Exam Mark: {s['exam']}/100\n"
        output += f"Overall %: {s['percent']:.2f}%\n"
        output += f"Grade: {s['grade']}\n"
        output += "-" * 30 + "\n"     #this separate each students record
        total_percent += s['percent']
    
    # calculate and show summary total of students and their average
    avg = total_percent / len(students)
    output += f"\nTotal Students: {len(students)}"
    output += f"\nAverage Percentage: {avg:.2f}%"
    display(output)


def view_individual():
    name = selected_student.get()  #get the seklected name from dropdown
    if not name or name == "Select a student":
        display("Please select a student from the dropdown.")
        return
    for s in students:
        if s["name"] == name:  #this finds the matching student
            out = f"Name: {s['name']}\nNumber: {s['num']}\nCoursework Total: {s['coursework']}/60\nExam Mark: {s['exam']}/100\nOverall %: {s['percent']:.2f}%\nGrade: {s['grade']}"
            display(out)
            return
        
def show_highest():
    if not students:
        display("No student data available.")
        return
    top = max(students, key=lambda x: x["percent"])  #getting the highest percentage
    text = f"Highest Scorer:\n\nName: {top['name']}\nNumber: {top['num']}\nCoursework: {top['coursework']}/60\nExam: {top['exam']}/100\nOverall %: {top['percent']:.2f}%\nGrade: {top['grade']}"
    display(text)

def show_lowest():
    if not students:
        display("No student data available.")
        return
    low = min(students, key=lambda x: x["percent"])  #getting lowest percentage
    text = f"Lowest Scorer:\n\nName: {low['name']}\nNumber: {low['num']}\nCoursework: {low['coursework']}/60\nExam: {low['exam']}/100\nOverall %: {low['percent']:.2f}%\nGrade: {low['grade']}"
    display(text)

button_style = {"width": 22, "bg": "#e2e6e7"}

#create and places the 3 buttons
btn_all = Button(button_frame, text="View All Student Records", command=view_all, **button_style)
btn_all.grid(row=0, column=0, padx=10, pady=5)
btn_high = Button(button_frame, text="Show Highest Score", command=show_highest, **button_style)
btn_high.grid(row=0, column=1, padx=10, pady=5)
btn_low = Button(button_frame, text="Show Lowest Score", command=show_lowest, **button_style)
btn_low.grid(row=0, column=2, padx=10, pady=5)

indiv_frame = Frame(root, bg="white")  #this creates another container
indiv_frame.pack(pady=10)
Label(indiv_frame, text="Select a Student:", bg="white", font=("Georgia", 12)).grid(row=0, column=0, padx=5)

# dropdown menu setup
selected_student = StringVar()  #this is the variable that holds the dropdown selection
selected_student.set("Select a student")  
dropdown = OptionMenu(indiv_frame, selected_student, "Select a student")  #placeholder, updated later
dropdown.grid(row=0, column=1, padx=5)

# button to view selected student's record
btn_individual = Button(indiv_frame, text="View Record", width=15, bg="#e2e6e7", command=view_individual)
btn_individual.grid(row=0, column=2, padx=5)

scrollbar = Scrollbar(root)  # vertical scrollbar
scrollbar.pack(side=RIGHT, fill=Y)

#this is the text box for showing the result
text_box = Text(root, wrap=WORD, yscrollcommand=scrollbar.set, width=80, height=18, bg="white", fg="black", font=("Georgia", 10))
text_box.pack(padx=15, pady=10)
scrollbar.config(command=text_box.yview)   #this will make the scrollbar work
text_box.config(state=DISABLED)  # make the text box read-only

students = data()   #this calls the data functon to load the file

if students:
    menu = dropdown["menu"]
    menu.delete(0, "end")  #this delete old entries
    for s in students:
        menu.add_command(label=s["name"], command=lambda name=s["name"]: selected_student.set(name))
    display(f"Loaded {len(students)} students.\nSelect a student or use the buttons above.")
else:
    display("No data loaded. Please check studentMarks.txt file.")

root.mainloop()
