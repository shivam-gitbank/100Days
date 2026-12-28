class brain:
    
    # init def for creating question, answer and score variables
    def __init__(self, question, answer):
        self.question = question
        self.answer = answer
        self.score = 0
    
    # HELPER FUNCTION FOR BOOL CONVERSION AND COMPARISON 
    def check_answer(self, user, answer):
        #turning str to bool value
        if user == answer:
            return True
        else:
            return False
        
    #ask question and update score
    def ask_question(self, is_on):
        print("Here's your question \n")
        print(f"{self.question}")
        user_ans = input("State your answer True or False --> ") # state for user answer

        # calling check answer to handle comparision for bool vs string
        if self.check_answer(user_ans, self.answer) == True:
            self.score += 1
            is_on = True
            print(f"correct answer ! current score {self.score}")
            return is_on
        else:
            is_on = False
            print(f"incorrect answer - your score is {self.score}") # passing in score when failed 
            return is_on
        
    
