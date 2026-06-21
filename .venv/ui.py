from tkinter import *

import quiz_brain
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"


class Quiz_UI():
    def __init__(self,quiz_brain:QuizBrain):

        self.window=Tk()
        
        self.quiz_brain=quiz_brain
        self.window.title("Quiz App")
        self.window.configure(background=THEME_COLOR, padx=20, pady=20)
        self.canvas=Canvas(self.window,width=400,height=350)

        self.score_label=Label(self.window,text="Score:0",pady=20,bg=THEME_COLOR, fg="white",font=("Arial",20,"bold"))
        self.text=self.canvas.create_text(200,175,width=380,text="Sample text bruh",fill=THEME_COLOR,font=("Arial",20,"italic"))
        self.check_image=PhotoImage(file="images/true.png")
        self.false_image=PhotoImage(file="images/false.png")
        self.check_button=Button(image=self.check_image, bg=THEME_COLOR,highlightthickness=0,command=self.check)
        self.cross_button=Button(image=self.false_image,bg=THEME_COLOR,highlightthickness=0,command=self.cross)

        self.score_label.grid(row=0,column=1)
        self.canvas.grid(row=1,column=0, columnspan=2,pady=40)
        self.check_button.grid(row=3,column=0)
        self.cross_button.grid(row=3,column=1)
        self.display_questions()

        self.window.mainloop()

    def display_questions(self):
        try:
            q_text=self.quiz_brain.next_question()
            self.canvas.itemconfig(self.text, text=q_text)
            self.canvas.config(bg="white")

        except IndexError:
            self.canvas.config(bg="lightgray")

            # 2. Change the canvas text to let them know it's over
            self.canvas.itemconfig(self.text, text=f"Game Over! 🏁\nThanks for playing.\nYou had a total score of {self.quiz_brain.score}/{self.quiz_brain.question_number}")

            # 3. Wait 2 seconds, then close the app down
            a = self.window.destroy
            self.window.after(3000, a)
         
        self.score_label.config(text=f"Score: {self.quiz_brain.score}")

    def wrong_button_press(self):
        return 'False'
    def right_button_press(self):
        return 'True'

    def check(self):
        a=self.right_button_press()
        if self.quiz_brain.check_answer(a)==True:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        
        display=self.display_questions
        
        self.window.after(1000,display)
       
        
    def cross(self):
        b=self.wrong_button_press()
        if self.quiz_brain.check_answer(b)==True:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        display=self.display_questions
        self.window.after(1000,display)

        

