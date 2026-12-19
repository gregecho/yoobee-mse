#Python Quiz Project

The aim is to build a Python quiz that loads questions from a file, checks a player’s answers, and displays their final score
Create a command-line quiz on a topic of your choice, such as Python, movies, or sports. Use object-oriented programming to represent the player and the questions. Your program should meet the requirements in sections A–E.
- A. Represent the player
Create a Player class that stores the player’s name, age, and score. Each new player should start with a score of 0. Ask for the player’s name and age when the program starts.
  > Tip. Think about which values you need to pass to __init__() and which value the class can set automatically. Use self to store information that belongs to each player.

- B. Represent and check a question
Create a Question class that stores a question prompt and its correct answer. Give it a method that returns True for a correct reply and False otherwise. Accept answers even if the player uses different capitalisation or adds spaces at the beginning or end.
  > Tip. Use .strip() and .lower() on both the player’s reply and the stored answer before comparing them. For example, “ wellington ” should match “Wellington”.

- C. Load questions from a file
Create a questions.json file with at least three questions. Each question should have a prompt and an answer. Read the file and create one Question object for each record.
  > Tip. Use json.load() to read the file. It will give you a list of dictionaries. Think about which two values from each dictionary you need to pass to the Question constructor.

- D. Run the quiz and display the score
Write a play() function that receives a player and a list of questions. Start the round with a score of 0. Show each prompt, read the player’s reply, and award one point for each correct answer. At the end, display the player’s name and score, for example “Mia, you scored 2 out of 3.”
  > Tip. Use a for loop to visit each question. Let the question’s checking method decide whether the reply is correct. Use len(questions) to find the total number of questions.
