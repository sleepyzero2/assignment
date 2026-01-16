#lists for teams 
competitors=[]
scores=[]
team=[]
ranks=[]
sport_type=[]
sports = ["football", "tenis", "pingpong", "coding"]

#funcshens
def sport():
    i=input("what sport will they be playing (football, tenis, ping pong, coding): ").lower().replace(" ", "")
    while True:
        if i in sports:
            sport_type.append(i)
            break
        elif i not in sports:
            i=input("please try again, type (football, tenis, ping pong, coding): ")
            if i in sports:
                sport_type.append(i)
                break
            break
        else:
            print("something has gone wrong within the if / elif code")
            print("exiting program...")
            exit()
            # for the score bord 
def tally():
    for _ in range(people):
        while True:
            score = int(input("Put the score (must be between 1 and 10): "))
            if 1 <= score <= 10: 
                scores.append(score)
                break
            else:
                print("Invalid score. Please enter a number between 1 and 10.")

    
def teams():
    for i in range(people):
        i=input("put the name you would like to add to the team: ")
        team.append(i)
def rank_system():
    for i in scores:
        if i > 5:
            rank = "rank 3"
            ranks.append(rank)
        elif i == 5:
            rank = "rank 2"
            ranks.append(rank)
        elif i < 5:
            rank = "rank 1"
            ranks.append(rank)

def rt_tuple(x):
    tuple(x)
    return x
def comprt():
    for i in range(20):
        i=input(f"{i + 1}. put the name you would like the competer to have: ")
        competitors.append(i)


#short cuts for saveing time 
BR = lambda: print('========================================')
SP= lambda: print('\n')
 

BR()
print('welcom to the score bord')
BR()
print ('here is your input opshins')
BR()
while  True:
    print(" team (1 \n add a turdement data (2 \n exit program (4")
    BR()
    op= int(input('put the path you wond like to go down \n >> ').lower())
    BR()
    #needs has been changed now needs funcshens added  

    # this is the opshen slect 
    if op == 1:
        BR()
        comp = rt_tuple(x=(competitors[0:5], competitors[5:10], competitors[10:15], competitors[15:20]))
        teamss = list(zip(team, scores, ranks, comp))
        for TN, PT, PR, COP in teamss: #score board so that people can view thier scores
            print(f"""
        Team: {TN}.
        competition player: {COP}
        Points: {PT}.
        Rank: {PR}
        """)
    elif op == 2:
        BR()
        people= int(input("how meany people do you want? : "))
        BR()
        sport()
        BR()
        teams()
        BR()
        tally()
        BR()
        rank_system()
        BR()
        comprt()
    elif op == 4:
        exit()
    else:
        BR()
        print('you have not done it proply')