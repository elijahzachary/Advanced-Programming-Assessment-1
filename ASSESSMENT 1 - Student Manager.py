from tkinter import * #imports tkinter
from tkinter import ttk, messagebox 

def DetermineGrade(Percentage): #if else function that returns a grade based on percentage score
    if Percentage >= 90:
        return "A"
    elif Percentage >= 80:
        return "B"
    elif Percentage >= 70:
        return "C"
    elif Percentage >= 60:
        return "D"
    else:
        return "F"

def SaveToFile(): 
    with open("C:/Users/user/Desktop/SY 2025-2026/Advanced Programming/ASSESSMENTS/studentMarks.txt", "w") as File:
        File.write(f"{len(StudentList)}\n") #function that opens student file for writing
        for S in StudentList:
            File.write(f"{S['ID']},{S['Name']},{S['CW1']},{S['CW2']},{S['CW3']},{S['Exam']}\n")

def LoadRecords(): #function that loads the students records from txt file
    Data = []
    with open("C:/Users/user/Desktop/SY 2025-2026/Advanced Programming/ASSESSMENTS/studentMarks.txt", "r") as File: #opening the file to read
        Lines = File.readlines()
        for L in Lines[1:]:
            Items = L.strip().split(',')
            if len(Items) == 6:
                ID, Name, CW1, CW2, CW3, Exam = Items
                CWTotal = int(CW1) + int(CW2) + int(CW3) #calculates student percentage
                Overall = (CWTotal + int(Exam)) / 2
                Data.append({ #saves student records as key value pairs
                    "ID": ID,
                    "Name": Name,
                    "CW1": int(CW1),
                    "CW2": int(CW2),
                    "CW3": int(CW3),
                    "Coursework": CWTotal,
                    "Exam": int(Exam),
                    "Overall": Overall
                })
    return Data #returns the data


StudentList = LoadRecords() #loads the record into a variable called StudentList

def DisplayAll():
    Output.delete(1.0, END) #clears the text box
    if not StudentList:
        Output.insert(END, "No student records found.\n")
        return
    Total, Count = 0, len(StudentList) #tracks overall percentage and number of students
    for R in StudentList: #loops through student list and finds grades
        Total += R["Overall"]
        Grade = DetermineGrade(R["Overall"])
        Output.insert(END,
                      f"Name: {R['Name']}\nID: {R['ID']}\nCoursework: {R['Coursework']}\n"
                      f"Exam: {R['Exam']}\nOverall: {R['Overall']:.2f}\nGrade: {Grade}\n\n") #returns student records into the textbox
    Avg = Total / Count
    Output.insert(END, f"Total Students: {Count}\nAverage Percentage: {Avg:.2f}\n") #prints class average


def ShowHighest():
    Output.delete(1.0, END) 
    if not StudentList:
        Output.insert(END, "No data to display.\n") #clears text box
        return
    Top = max(StudentList, key=lambda x: x["Overall"]) #Finds student with highest overall
    G = DetermineGrade(Top["Overall"])
    Output.insert(END, f"Top Student:\n\nName: {Top['Name']}\nID: {Top['ID']}\n"
                       f"Overall: {Top['Overall']:.2f}\nGrade: {G}\n") #displays the students data


def ShowLowest():
    Output.delete(1.0, END)
    if not StudentList:
        Output.insert(END, "No data to display.\n") #clears text box
        return
    Low = min(StudentList, key=lambda x: x["Overall"]) #finds student with lowest overall
    G = DetermineGrade(Low["Overall"])
    Output.insert(END, f"Lowest Scoring Student:\n\nName: {Low['Name']}\nID: {Low['ID']}\n"
                       f"Overall: {Low['Overall']:.2f}\nGrade: {G}\n") #prints student info


def DisplaySingle(): #function to display student chosen from dropdown
    Name = SelectedName.get()
    Output.delete(1.0, END) #clears textbox
    for S in StudentList:
        if S["Name"] == Name:
            G = DetermineGrade(S["Overall"])
            Output.insert(END,
                          f"Name: {S['Name']}\nID: {S['ID']}\nCoursework: {S['Coursework']}\n"
                          f"Exam: {S['Exam']}\nOverall: {S['Overall']:.2f}\nGrade: {G}\n") #finds student and displays info
            return
    Output.insert(END, "Student not found.\n") #return if student isnt found


def AddRecord():
    def ConfirmAdd():
        New = {
            "ID": IDBox.get(),
            "Name": NameBox.get(),
            "CW1": int(C1Box.get()),
            "CW2": int(C2Box.get()),
            "CW3": int(C3Box.get()),
            "Exam": int(ExamBox.get()) #collects input values
        }
        New["Coursework"] = New["CW1"] + New["CW2"] + New["CW3"]
        New["Overall"] = (New["Coursework"] + New["Exam"]) / 2 #calculates new data
        StudentList.append(New)
        SaveToFile() #functiion that saves data to text file
        AddWin.destroy()
        messagebox.showinfo("Added", f"{New['Name']} added successfully.")
        DisplayAll()

    AddWin = Toplevel(MainWindow) #the window for adding student
    AddWin.title("Add Student Record")
    AddWin.geometry("300x330")
    AddWin['bg'] = "#D1CBCD"
    fields = [("ID", "IDBox"), ("Name", "NameBox"), ("CW1", "C1Box"),
              ("CW2", "C2Box"), ("CW3", "C3Box"), ("Exam", "ExamBox")]
    Entries = {}
    for i, (lbl, var) in enumerate(fields):
        Label(AddWin, text=lbl, bg="#D1CBCD").grid(row=i, column=0, pady=5, padx=5)
        e = Entry(AddWin)
        e.grid(row=i, column=1, pady=5, padx=5)
        Entries[var] = e
    IDBox, NameBox, C1Box, C2Box, C3Box, ExamBox = (Entries[k] for k in Entries)
    Button(AddWin, text="Add", command=ConfirmAdd).grid(row=6, column=0, columnspan=2, pady=10)


def DeleteRecord():
    def ConfirmDelete(): #same function as the adding student data except it removes data instead of adding
        Target = DeleteBox.get()
        for S in StudentList:
            if S["ID"] == Target or S["Name"] == Target:
                StudentList.remove(S)
                SaveToFile()
                DeleteWin.destroy()
                messagebox.showinfo("Deleted", f"{S['Name']} removed.")
                DisplayAll()
                return
        messagebox.showwarning("Not Found", "No matching record found.")

    DeleteWin = Toplevel(MainWindow) #popwindow for deleting
    DeleteWin.title("Delete Record")
    DeleteWin.geometry("300x150")
    DeleteWin['bg'] = "#D1CBCD"
    Label(DeleteWin, text="Enter ID or Name:", bg="#D1CBCD").pack(pady=10)
    DeleteBox = Entry(DeleteWin)
    DeleteBox.pack(pady=5)
    Button(DeleteWin, text="Delete", command=ConfirmDelete).pack(pady=10)


def UpdateRecord():
    def LoadStudent():
        Target = SearchBox.get() #popwindow that asks to enter student name or ID
        for S in StudentList:
            if S["ID"] == Target or S["Name"] == Target:
                NameVar.set(S["Name"])
                CW1Var.set(S["CW1"])
                CW2Var.set(S["CW2"])
                CW3Var.set(S["CW3"])
                ExamVar.set(S["Exam"]) #when clicking load it loads students current data wherein the user can then edit 
                return
        messagebox.showwarning("Not Found", "Student not found.")

    def SaveChanges():
        Target = SearchBox.get()
        for S in StudentList:
            if S["ID"] == Target or S["Name"] == Target:
                S["Name"] = NameVar.get()
                S["CW1"], S["CW2"], S["CW3"], S["Exam"] = int(CW1Var.get()), int(CW2Var.get()), int(CW3Var.get()), int(ExamVar.get())
                S["Coursework"] = S["CW1"] + S["CW2"] + S["CW3"]
                S["Overall"] = (S["Coursework"] + S["Exam"]) / 2
                SaveToFile()
                UpdateWin.destroy()
                messagebox.showinfo("Updated", "Record updated successfully.")
                DisplayAll()
                return #once save is clicked all the newly entered data is saved to the record.

    UpdateWin = Toplevel(MainWindow)
    UpdateWin.title("Update Student")
    UpdateWin.geometry("320x300")
    UpdateWin['bg'] = "#D1CBCD"

    Label(UpdateWin, text="Enter ID or Name:", bg="#D1CBCD").pack(pady=5)
    SearchBox = Entry(UpdateWin)
    SearchBox.pack(pady=5)
    Button(UpdateWin, text="Load", command=LoadStudent).pack(pady=5)

    NameVar, CW1Var, CW2Var, CW3Var, ExamVar = StringVar(), StringVar(), StringVar(), StringVar(), StringVar()
    for lbl, var in [("Name", NameVar), ("CW1", CW1Var), ("CW2", CW2Var), ("CW3", CW3Var), ("Exam", ExamVar)]:
        Label(UpdateWin, text=lbl, bg="#D1CBCD").pack()
        Entry(UpdateWin, textvariable=var).pack()

    Button(UpdateWin, text="Save", command=SaveChanges).pack(pady=10)


def SortRecords():
    def ConfirmSort(): #function that sorts the displayed data in either descending or ascending order depending on score
        Order = OrderBox.get()
        reverse = True if Order == "Descending" else False
        StudentList.sort(key=lambda x: x["Overall"], reverse=reverse)
        SaveToFile()
        SortWin.destroy()
        DisplayAll()

    SortWin = Toplevel(MainWindow) #another popup window for this function
    SortWin.title("Sort Records")
    SortWin.geometry("280x150")
    SortWin['bg'] = "#D1CBCD"
    Label(SortWin, text="Sort Order:", bg="#D1CBCD").pack(pady=10)
    OrderBox = ttk.Combobox(SortWin, values=["Ascending", "Descending"], state="readonly")
    OrderBox.current(0)
    OrderBox.pack(pady=5)
    Button(SortWin, text="Sort", command=ConfirmSort).pack(pady=10)
#Main window interface
MainWindow = Tk()
MainWindow.title("Student Manager")
MainWindow.geometry("700x450")
MainWindow.resizable(False, False)
MainWindow['bg'] = "#D1CBCD"
for c in range(4): MainWindow.columnconfigure(c, weight=1)

Title = Label(MainWindow, text="Student Manager", font=("Arial", 22, "bold"), bg="#D1CBCD")
Title.grid(row=0, column=0, columnspan=4, pady=10)

Button(MainWindow, text="View All", width=15, command=DisplayAll).grid(row=1, column=0, pady=5)
Button(MainWindow, text="Highest", width=15, command=ShowHighest).grid(row=1, column=1, pady=5)
Button(MainWindow, text="Lowest", width=15, command=ShowLowest).grid(row=1, column=2, pady=5)
Button(MainWindow, text="Sort", width=15, command=SortRecords).grid(row=1, column=3, pady=5)

Button(MainWindow, text="Add", width=15, command=AddRecord).grid(row=2, column=0, pady=5)
Button(MainWindow, text="Delete", width=15, command=DeleteRecord).grid(row=2, column=1, pady=5)
Button(MainWindow, text="Update", width=15, command=UpdateRecord).grid(row=2, column=2, pady=5)

Label(MainWindow, text="View Individual:", bg="#D1CBCD", font=("Arial", 12)).grid(row=3, column=0, pady=5, sticky="e")
Names = [S["Name"] for S in StudentList]
SelectedName = StringVar()
ttk.Combobox(MainWindow, textvariable=SelectedName, values=Names, state="readonly", width=18).grid(row=3, column=1, pady=5)
Button(MainWindow, text="View", width=10, command=DisplaySingle).grid(row=3, column=2, pady=5)

Output = Text(MainWindow, width=80, height=12, font=("Arial", 10))
Output.grid(row=4, column=0, columnspan=4, padx=10, pady=10)  #textbox that displays data depending on what is clicked
#all the widgets and their commands placed using grid
MainWindow.mainloop() #starts the program 

