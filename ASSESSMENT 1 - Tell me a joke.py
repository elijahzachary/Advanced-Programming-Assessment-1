from tkinter import * #imports all tkinter class
import random #imports random

def import_jokes():
    jokes=[] #creates a list that stores joke pairs
    with open("C:/Users/user/Downloads/randomJokes.txt","r") as file: #opens the txt file for reading
        for line in file: #loops through each line
            if "?" in line: #finds "?" in each line
                parts = line.strip().split("?",1) #splits the line at first ? #
                jokes.append((parts[0]+"?",parts[1]))
        return jokes #returns list of all jokes

jokes = import_jokes()
current_joke = ("", "") #current joke is a tuple that holds current setup and punchline
#user interface
root=Tk()
root.title("Tell me a joke")
root.geometry('400x250')
root.resizable(False,False)
root.configure(bg='#E3E1E1')

jokesetup=Text(root,height=4,width=40,fg="#78BEF0")
jokesetup.pack(pady=10)
jokesetup.insert("1.0","Setup will appear here...") #simple textbox widget displays where setup will show

jokepunchline=Text(root,height=3,width=40,fg="#F0787E")
jokepunchline.pack(pady=10)
jokepunchline.insert("1.0","Punchline will appear here...") #textbox that displays where punchline will show

def show_setup():
    jokesetup.delete("1.0","end") #clears textbox for setupd
    jokepunchline.delete("1.0","end") #clears textbox for punchline
    global current_joke
    current_joke = random.choice(jokes)
    jokesetup.insert("1.0", current_joke[0]) #inserts part 0  of joke into setup textbox

def show_punchline():
    jokepunchline.delete("1.0","end")
    jokepunchline.insert("1.0", current_joke[1]) #inserts part 1 of joke into punchline textbox
    
setupbtn = Button(root,text="Setup",command=show_setup)
setupbtn.place(x=120,y=175)

punchlinebtn = Button(root,text="Punchline",command=show_punchline)
punchlinebtn.place(x=175,y=175)

quitbtn = Button(root,text="Quit",command=root.quit)
quitbtn.place(x=250,y=175) #simple widget 

root.mainloop() #starts the program