#main for true and false question code
from question_model import questions
from data import question_data
from quiz_brain import brain

# Filling up the question bank
question_bank = [] # empty list to be used as current instance question bank 
for i in question_data:
   question_bank.append(questions(i["text"],i["answer"])) # creation of question bank list as per index of question data, 
  
# GAME ON and SCORE CALC
game_on = True
while game_on == True:
    game_on = brain(question_bank, game_on)
    if game_on == False:
        break
