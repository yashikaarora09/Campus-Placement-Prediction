from tkinter import *
from tkinter import messagebox
import joblib
import numpy as np
from sklearn import *
import tkinter.font as font
import pandas as pd

def show_entry_fields():
    def get_float(entry, name):
        val = entry.get().strip()
        if val == "":
            messagebox.showerror("Input error", f"Please enter {name}.")
            return None
        try:
            return float(val)
        except ValueError:
            messagebox.showerror("Input error", f"Invalid numeric value for {name}: {val}")
            return None

    # validate dropdown selections
    if clicked.get().strip() == "":
        messagebox.showerror("Input error", "Please select Gender.")
        return
    if clicked1.get().strip() == "":
        messagebox.showerror("Input error", "Please select SSC board.")
        return
    if clicked6.get().strip() == "":
        messagebox.showerror("Input error", "Please select HSC board.")
        return
    if clicked2.get().strip() == "":
        messagebox.showerror("Input error", "Please select HSC specialization.")
        return
    if clicked3.get().strip() == "":
        messagebox.showerror("Input error", "Please select Degree type.")
        return
    if clicked4.get().strip() == "":
        messagebox.showerror("Input error", "Please select Work Experience.")
        return
    if clicked5.get().strip() == "":
        messagebox.showerror("Input error", "Please select MBA specialization.")
        return

    text = clicked.get()
    if text == "Male":
        p1 = 1
    else:
        p1 = 0

    p2 = get_float(e2, "Secondary Education percentage- 10th Grade")
    if p2 is None:
        return

    text = clicked1.get()
    if text == "Central":
        p3 = 1
    else:
        p3 = 0

    p4 = get_float(e4, "Higher Secondary Education percentage- 12th Grade")
    if p4 is None:
        return

    text = clicked6.get()
    if text == "Central":
        p5 = 1
    else:
        p5 = 0

    text = clicked2.get()
    if text == "Science":
        p6 = 2
    elif text == "Commerce":
        p6 = 1
    else:
        p6 = 0

    p7 = get_float(e7, "Degree Percentage")
    if p7 is None:
        return

    text = clicked3.get()
    if text == "Sci&Tech":
        p8 = 2
    elif text == "Comm&Mgmt":
        p8 = 1
    else:
        p8 = 0

    text = clicked4.get()
    if text == "Yes":
        p9 = 1
    else:
        p9 = 0

    p10 = get_float(e10, "Enter test percentage")
    if p10 is None:
        return

    text = clicked5.get()
    if text == "Mkt&HR":
        p11 = 1
    else:
        p11 = 0

    p12 = get_float(e12, "MBA percentage")
    if p12 is None:
        return

    try:
        model = joblib.load('A:\Codes\Projects\Campus placement prediction\model_campus_placement')
    except Exception as exc:
        messagebox.showerror("Model error", f"Could not load model: {exc}")
        return

    new_data = pd.DataFrame({
        'gender': p1,
        'ssc_p': p2,
        'ssc_b': p3,
        'hsc_p': p4,
        'hsc_b': p5,
        'hsc_s': p6,
        'degree_p': p7,
        'degree_t': p8,
        'workex': p9,
        'etest_p': p10,
        'specialisation': p11,
        'mba_p': p12,
    }, index=[0])

    result = model.predict(new_data)
    result1 = None
    try:
        result1 = model.predict_proba(new_data)
    except Exception:
        # some models don't implement predict_proba
        pass

    if result[0] == 0:
        Label(master, text="Can't Placed").grid(row=31)
    else:
        Label(master, text="Student Will be Placed With Probability of", font=("Arial", 15)).grid(row=31)
        if result1 is not None:
            Label(master, text=round(result1[0][1], 2) * 100, font=("Arial", 15)).grid(row=33)
            Label(master, text="Percent", font=("Arial", 15)).grid(row=34)
        else:
            Label(master, text="(probability not available)", font=("Arial", 15)).grid(row=33)

master = Tk()
master.title("Campus Placement Prediction System")


label = Label(master, text = "Campus Placement Prediction System"
                          , bg = "green", fg = "white",font=("Arial", 20)) \
                               .grid(row=0,columnspan=2)


Label(master, text="Gender",font=("Arial", 15)).grid(row=1)
Label(master, text="Secondary Education percentage- 10th Grade",font=("Arial", 15)).grid(row=2)
Label(master, text="Board of Education",font=("Arial", 15)).grid(row=3)
Label(master, text="Higher Secondary Education percentage- 12th Grade",font=("Arial", 15)).grid(row=4)
Label(master, text="Board of Education",font=("Arial", 15)).grid(row=5)
Label(master, text="Specialization in Higher Secondary Education",font=("Arial", 15)).grid(row=6)
Label(master, text="Degree Percentage",font=("Arial", 15)).grid(row=7)
Label(master, text="Under Graduation(Degree type)- Field of degree education",font=("Arial", 15)).grid(row=8)
Label(master, text="Work Experience",font=("Arial", 15)).grid(row=9)
Label(master, text="Enter test percentage",font=("Arial", 15)).grid(row=10)
Label(master, text="branch specialization",font=("Arial", 15)).grid(row=11)
Label(master, text="MBA percentage",font=("Arial", 15)).grid(row=12)
clicked = StringVar()
options = ["Male","Female"]

clicked1 = StringVar()
options1 = ["Central","Others"]

clicked2 = StringVar()
options2 = ["Science","Commerce","Arts"]

clicked3 = StringVar()
options3 = ["Sci&Tech","Comm&Mgmt","Others"]

clicked4 = StringVar()
options4 = ["Yes","No"]

clicked5 = StringVar()
options5 = ["Mkt&HR","Mky&Fin"]

clicked6 = StringVar()
options6 = ["Central","Others"]
e1 = OptionMenu(master , clicked , *options )
e1.configure(width=13)
e2 = Entry(master)
e3 = OptionMenu(master , clicked1 , *options1 )
e3.configure(width=13)
e4 = Entry(master)
e5 = OptionMenu(master , clicked6 , *options6)
e5.configure(width=13)
e6 = OptionMenu(master , clicked2 , *options2)
e6.configure(width=13)
e7 = Entry(master)
e8 = OptionMenu(master , clicked3 , *options3)
e8.configure(width=13)
e9 = OptionMenu(master , clicked4 , *options4)
e9.configure(width=13)
e10 = Entry(master)
e11 = OptionMenu(master , clicked5 , *options5)
e11.configure(width=13)
e12 = Entry(master)


e1.grid(row=1, column=1)
e2.grid(row=2, column=1)
e3.grid(row=3, column=1)
e4.grid(row=4, column=1)
e5.grid(row=5, column=1)
e6.grid(row=6, column=1)
e7.grid(row=7, column=1)
e8.grid(row=8, column=1)
e9.grid(row=9, column=1)
e10.grid(row=10, column=1)
e11.grid(row=11, column=1)
e12.grid(row=12, column=1)
buttonFont = font.Font(family='Helvetica', size=16, weight='bold')
Button(master, text='Predict',height= 1, width=8,activebackground='#00ff00',font=buttonFont,bg='black', fg='white',command=show_entry_fields).grid()

mainloop()