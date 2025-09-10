from data import question_data
from question_model import Question
from quiz_brain import QuizBrain
from ui import QuizInterface


qb=[Question(ques["question"],ques["correct_answer"]) for ques in question_data]

quiz=QuizBrain(qb)
qu=QuizInterface(quiz)
