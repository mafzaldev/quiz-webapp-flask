class Question:
    def __init__(self, question, option1, option2, option3, option4, correct, qnum):
        self.question = question
        self.option1 = option1
        self.option2 = option2
        self.option3 = option3
        self.option4 = option4
        self.correct = correct
        self.qnum = qnum

class Score:
    def __init__(self, name, email, score):
        self.name = name
        self.email = email
        self.score = score

def get_field(line, index):
    return line.split(",")[index]

def create_question_object(row, number):
    return Question(
        get_field(row, 0),
        get_field(row, 1),
        get_field(row, 2),
        get_field(row, 3),
        get_field(row, 4),
        get_field(row, 5),
        number,
    )

def create_score_object(row):
    return Score(get_field(row, 0), get_field(row, 1), get_field(row, 3))