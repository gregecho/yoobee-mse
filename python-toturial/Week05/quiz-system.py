import json

class Question:
    def __init__(self, prompt:str, answer:str):
        self.prompt = prompt
        self.answer = answer
        
    def check(self, reply:str):
        return reply.strip().lower() == self.answer.lower()
        
class Player:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.__score = 0
        
    @property
    def score(self):
        return self.__score
    
    # Don't need validation since the score will be set by program
    # instead of user
    @score.setter
    def score(self, score):
        self.__score = score
        
# Global const variable to makesure load once
questions: list[Question] = []
def load_questions():
    # Open the file in read mode ('r') with UTF-8 encoding
    with open("questions.json", "r", encoding="utf-8") as file:
        content = json.load(file)
        for question in content:
            questions.append(Question(question["prompt"], question["answer"]))
            

def play():
    name = input("Enter your name: ")
    age = input("Enter your age: ")
    player = Player(name=name, age=age)
    
    for question in questions:
        reply = input(question.prompt + " ")
        if question.check(reply):
            player.score += 1
    print(f"{player.name}! you scored {player.score} out of {len(questions)}")

    
if __name__ == '__main__':
    # --- Interactive Loop Example ---
    load_questions() # Load once for at the beginning of the game

    while True:
        play()