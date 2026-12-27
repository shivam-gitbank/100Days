from question_model import questions
from data import question_data


question_bank = [] # empty list to be used as current instance question bank 
for i in question_data:
   question_bank.append(questions(i["text"],i["answer"])) # creation of question bank list as per index of question data, 
   
  
print(question_bank[2].answer)