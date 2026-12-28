class brain:
    
    # init def for creating question, answer and score variables
    def __init__(self, question, answer):
        self.question = question
        self.answer = answer
        self.score = 0
    
    # HELPER FUNCTION FOR BOOL CONVERSION AND COMPARISON 
    def check_answer(self, user, answer):
        #turning str to bool value
        if user == "True":
            user_bool = True
        else:
            user_bool = False

        # bool to bool comparison 
        if user_bool == answer:
            return True
        else:
            return False
        

    #ask question and update score
    def ask_question(self, is_on):
        print("Here's your question \n")
        print(f"{self.question}")
        user_ans = input("State your answer True or False --> ") # state for user answer
        result = self.check_answer(user_ans, self.answer)
        # calling check answer to handle comparision for bool vs string
        if result == True:
            self.score += 1
            print("correct answer !")
        else:
            is_on = False
            print("incorrect answer")
        return is_on
        
    
