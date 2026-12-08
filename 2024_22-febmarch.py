StudentName = []
StudentTime = []
#StudetTime is number of minutes in front of the screen per day
StudentTotalTime = []
Count_for_days_with_more_than_300_minutes = []
AverageTime = []

ClassSize = 0
id=0
lowest = 24*60 #Lowest is set to 24 hours in minutes
total = 0

for i in range(0, ClassSize):
    bol = True
    while bol == True:
        name = input("Please enter student name: ")
        for i in StudentName:
            if name == i:
                print("Name found")
                id = i
                bol = False
            else:
                print("Name not found")
                bol = True

    for i in range(0,7):
        time = float(input(f"Please enter your daily screen time in minutes for day {i + 1}: "))
        StudentTime[id].append(time)
        StudentTotalTime[id] += time
        if time > 300:
            Count_for_days_with_more_than_300_minutes[id] += 1

    AverageTime[id] = StudentTotalTime[id] / 7


average = total / (ClassSize * 7)

for i in range(0, ClassSize):
    if StudentTotalTime[i] < lowest:
        lowest = StudentTotalTime[i]
        id = i

lowest_student_name = StudentName[id]

def minutes_to_hours_and_minutes(minutes):
    hours = minutes // 60
    remaining_minutes = minutes % 60
    return hours, remaining_minutes


for i in range(0, ClassSize):
    hours, remaining_minutes = minutes_to_hours_and_minutes(StudentTotalTime[i])
    print(f"{StudentName[i]} has a total screen time of {hours} hours and {remaining_minutes} minutes for the week.")
    print(f"{StudentName[i]} has {Count_for_days_with_more_than_300_minutes[i]} days with more than 300 minutes of screen time.")
    print(f"{StudentName[i]}'s average daily screen time is: {AverageTime[i]} minutes")
    print("---------------------------------------------------------------------------")

print(f"The average screen time for the class is: {average} minutes")
print(f"The student with the lowest screen time is: {lowest_student_name} with {lowest} minutes")
