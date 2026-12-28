from question_model import questions
from data import question_data
from quiz_brain import Brain

question_bank = [] # empty list to be used as current instance question bank 
for i in question_data:
   question_bank.append(questions(i["text"],i["answer"])) # creation of question bank list as per index of question data, 
  

game_on = True
while game_on == True:
    for i in question_bank:
        play = Brain(i.question, i.answer)
