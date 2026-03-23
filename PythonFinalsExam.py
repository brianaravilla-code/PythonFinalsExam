class QuestionOne:
    def __init__(self, name, score):
        self.name = name
        self.score = score
        
    persons = [
        ("Kurt", 15),
        ("Carl", 23),
        ("JK", 22),
        ("James", 30),
        ("Kelvin", 9),
        ("Haze", 18),
        ("Gaze", 10),
        ("Soap", 20),
        ("Price", 28),
        ("McQueen", 26),
        ("Bascreveil", 25),
        ("Luna", 16),
        ("Ian", 21),
        ("Joel", 18)
    ]
    count = 0
    num = 0
    search = int(input("Enter a Score: "))
   
    print("Person with the same or lower score than", search)
    for name, score in persons:
        if score <= search:
            print("Name:", name, "score:", score)
            count += 1
            num += score
            
    avg = num / count
    print(avg)
            

    
    

            
class QuestionTwo:
    import random

    Shuffle = [5, 7, 10, 1, 2, 4, 9, 8, 3, 6]
    random.shuffle(Shuffle)

    print(f"Shuffled List: {Shuffle}")
    Shuffle.sort()
    print(f"Sorted list: {Shuffle}")

            
            
    
    
