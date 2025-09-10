import html
class QuizBrain:
    def __init__(self, question_list):
        self.score = 0
        self.question_number = 0
        self.question_list = question_list

    def still_has_questions(self):
        return self.question_number < len(self.question_list)

    def next_question(self):
        self.c_question = self.question_list[self.question_number]
        self.question_number+=1
        return f"Q.{self.question_number} : {html.unescape(self.c_question.text)}"

    def check_answer(self,x):
        y=self.c_question.answer
        if x.lower() == y.lower():
            self.score+=1
            return True
        else:
            return False