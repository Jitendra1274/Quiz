from tkinter import *
from quiz_brain import QuizBrain
THEME_COLOR = "#375362"
class QuizInterface():
    def __init__(self,quiz: QuizBrain):
        self.quiz=quiz
        self.window = Tk()
        self.window.title("Quiz")
        self.window.configure(padx=20, pady=20,background=THEME_COLOR)

        self.label = Label(text=f"Score:{self.quiz.score}",fg="white", bg=THEME_COLOR)
        self.label.grid(column=1,row=0)

        self.canvas = Canvas(width=300, height=250, highlightthickness=0, bg="white")
        self.text2 = self.canvas.create_text(150,125,width=260,text="",font=("Ariel", 20, "italic"))
        self.canvas.grid(column=0, row=1, columnspan=2, pady=50)

        self.ques()

        my_image1 = PhotoImage(file="images/true.png")
        self.button1=Button(image=my_image1, highlightthickness=0,bg=THEME_COLOR, command=self.check_true)
        self.button1.grid(column=0, row=2)

        my_image2 = PhotoImage(file="images/false.png")
        self.button2=Button(image=my_image2, highlightthickness=0,bg=THEME_COLOR, command=self.check_false)
        self.button2.grid(column=1, row=2)

        self.window.mainloop()

    def ques(self):
        self.canvas.config(bg="white")
        self.label.config(text=f"Score:{self.quiz.score}")
        if self.quiz.still_has_questions():
            q=self.quiz.next_question()
            self.canvas.itemconfig(self.text2, text=q)
        else:
            self.canvas.itemconfig(self.text2, text="You've reached the end of the quiz.")
            self.button1.config(state=DISABLED)
            self.button2.config(state=DISABLED)

    def check_true(self):
        a=self.quiz.check_answer("True")
        self.update_score(a)


    def check_false(self):
        b=self.quiz.check_answer("False")
        self.update_score(b)

    def update_score(self,boolean):
        if boolean:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        self.window.after(1000,func=self.ques)
