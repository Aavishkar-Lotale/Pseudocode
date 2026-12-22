Clubs = [] #1D | 12 teams
Statistics = [] #2D [won, drawn, lost]
Points = [] #1D

#win  = 12
#draw = 5
#loss = 0

#validation of matches played
while True:
    Matches = int(input("Please enter the number of matches played: "))
    if Matches < 0 or Matches > 22 :
        print("Invalid number of matches. Please enter a value between 0 and 22.")
    else:
        break

#filling data for each team in one for loop to sync the indexing
for i in range(1,13):
    club_name = input(f"Please enter the name of club at index {i}: ")
    Clubs.append(club_name)
    while True:
        won = int(input(f"Please enter the number of matches won by {club_name}: "))
        drawn = int(input(f"Please enter the number of matches drawn by {club_name}: "))
        lost = int(input(f"Please enter the number of matches lost by {club_name}: "))
        if won + drawn + lost != Matches:
            print(f"The total matches played by {club_name} does not equal {Matches}. Please re-enter the statistics.")
        else:
            break
    Statistics.append([won, drawn, lost])

    Points.append((won * 12) + (drawn * 5) + (lost * 0))

highest = 0
highestIndexes = []

#check higest score and output the club with the highest score or the clubs with the highest score if there is a tie
for i in range(len(Points)):
    if Points[i] > highest:
        highest = Points[i]
        highestIndexes = [i]

for i in range(len(Points)):
    if Points[i] == highest and i not in highestIndexes:
        highestIndexes.append(i)

#output the club(s) with the highest score
if len(highestIndexes) == 1:
    print(f"The club with the highest score is {Clubs[highestIndexes[0]]} with {Points[highestIndexes[0]]} points.")
else:
    print("The clubs with the highest score are:")
    for i in highestIndexes:
        print(f"  {Clubs[i]} with {Points[i]} points.")