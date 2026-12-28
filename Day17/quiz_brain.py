class Brain:
    
    # init def for creating question, answer and score variables
    def _init__(self, question, answer):
        self.qusetion = question
        self.answer = answer
        self.score = 0
    
    #ask question and update score
    def ask_question(self):
        question = self.question
        print("Here's your question \n")
        print(f"{question}")
        user_ans = input("State your answer True or False --> ") # state for user answer
        if user_ans == "True" and self.answer == True:
            self.score += 1
            print("Thats correct! ")
        elif user_ans == "False" and self.answer == False:
            self.score += 1
            print("That's correct! ")
        else:
            print("Incorrect Answer!, GAME OVER !!!")
            print(f"your curret score is {self.score}")
