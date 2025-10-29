from tkinter import *

from tkinter import messagebox
import random


root = None
score = 0
questionum = 0
difficulty = 0
n1 = 0
n2 = 0
operation = ''
correct = 0
attempt = 1
answer_entry = None
problem = None

def displaymenu():
    global root
    clear_window()

    title = Label(root, text="Pick your poison", font=("Times New Roman", 26), bg='Dark red', fg="White")
    title.pack(pady=10)

    ROOK = Button(root, text="Rookie",  padx=15,pady=5,
                     relief="raised", borderwidth=2, cursor="hand2",
                     
                     command=lambda: StartQuiz(1))
    ROOK.pack(pady=5)

    ITE = Button(root, text="Intermediate",padx=15,pady=5, 
                    relief="raised", borderwidth=2, cursor="hand2",
                   
                    command=lambda: StartQuiz(2))
    ITE.pack(pady=5)

    ADV = Button(root, text="Advanced", padx=15,pady=5,
                    relief="raised", borderwidth=2, cursor="hand2",
                   
                    command=lambda: StartQuiz(3))
    ADV.pack(pady=5)


def StartQuiz(level):
    global difficulty, score, questionum
    difficulty = level
    score = 0
    questionum = 0
    ShowQuestion()


def RandomNum(level):
    if level == 1:
        return random.randint(1, 9)
    elif level == 2:
        return random.randint(10, 99)
    elif level == 3:
        return random.randint(100, 999)
    else:
        return 0


def DecideOperation():
    return random.choice(['+', '-'])


def ShowQuestion():
    global questionum, n1, n2, operation, correct, attempt, answer_entry, problem

    if questionum >= 10:
        ShowResults()
        return

    n1 = RandomNum(difficulty)
    n2 = RandomNum(difficulty)
    operation = DecideOperation()

    if operation == '+':
        correct = n1 + n2
    else:
        correct = n1 - n2

    attempt = 1
    clear_window()

    problem = Label(root, text=f"{n1} {operation} {n2} =", font=("Times New Roman", 14))
    problem.pack(pady=20)

    answer_entry = Entry(root, font=("Arial", 12), justify='center', width=10)
    answer_entry.pack(pady=10)
    answer_entry.focus()
    answer_entry.bind('<Return>', lambda e: CheckAnswer())

    submit_btn = Button(root, text="Submit", command=CheckAnswer, font=("Times New Roman", 12))
    submit_btn.pack(pady=10)

    q_label = Label(root, text=f"Question {questionum + 1}/10", font=("Times New Roman", 16),bg="Dark red",fg="white")
    q_label.pack(pady=10)


def CheckAnswer():
    global score, questionum, attempt, answer_entry, correct

    try:
        user_ans = int(answer_entry.get())
    except ValueError:
        messagebox.showerror("Invalid", "Please enter a valid number.")
        return

    if user_ans == correct:
        if attempt == 1:
            score += 10
            messagebox.showinfo("Correct!", "Correct! +10 points")
        else:
            score += 5
            messagebox.showinfo("Correct!", "Correct on second try! +5 points")
        questionum += 1
        ShowQuestion()
    else:
        if attempt == 1:
            messagebox.showwarning("Incorrect", "Incorrect. Try once more.")
            attempt = 2
            answer_entry.delete(0, tk.END)
            answer_entry.focus()
        else:
            messagebox.showerror("Incorrect", f"Incorrect again. The correct answer was {correct}.")
            questionum += 1
            ShowQuestion()



def ShowResults():
    global score
    clear_window()

    result_label = Label(root, text=f"Your final score: {score} / 100", font=("Times New Roman", 16))
    result_label.pack(pady=20)

    rank = get_rank(score)
    rank_label = Label(root, text=f"Rank: {rank}", font=("Times New Roman", 14))
    rank_label.pack(pady=10)

    play_again_btn = Button(root, text="Play Again", command=displaymenu, font=("Times New Roman", 12))
    play_again_btn.pack(pady=10)

    quit_btn = Button(root, text="Quit", command=root.quit, font=("Times New Roman", 12))
    quit_btn.pack(pady=5)


def get_rank(score_val):
    if score_val >= 90:
        return "A+"
    elif score_val >= 80:
        return "A"
    elif score_val >= 70:
        return "B"
    elif score_val >= 60:
        return "C"
    else:
        return "F"


def clear_window():
    for widget in root.winfo_children():
        widget.destroy()


if __name__ == "__main__":
    root = Tk()
    root.title("Additon and Subtraction Quiz")
    root.geometry("300x300")
    root.configure(bg='dark red')
    root.resizable(False, False)
    displaymenu()
    root.mainloop()

                  
        