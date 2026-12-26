from random import randint

Grid = [["P", ".", ".", ".", "."],
        [".", ".", ".", ".", "."],
        [".", ".", ".", ".", "."],
        [".", ".", ".", ".", "."],
        [".", ".", ".", ".", "."]]

x=0
y=0

def placeRandomX():
    global x, y
    x = randint(1, 4)
    y = randint(1, 4)
    Grid[y][x] = 'X'

mx=0
my=0

def movement(direction):
    global mx, my
    Grid[my][mx] = '.' 
    if direction.lower() == "up":
        if my > 0:
            my -= 1
            Grid[my][mx] = 'P'
            return True
        else:
            print("You can't move up. You're at the top edge of the grid.")
            return False
    elif direction.lower() == "down":
        if my < 4:
            my += 1
            Grid[my][mx] = 'P'
            return True
        else:
            print("You can't move down. You're at the bottom edge of the grid.")
            return False
    elif direction.lower() == "left":
        if mx > 0:
            mx -= 1
            Grid[my][mx] = 'P'
            return True
        else:
            print("You can't move left. You're at the left edge of the grid.")
            return False
    elif direction.lower() == "right":
        if mx < 4:
            mx += 1
            Grid[my][mx] = 'P'
            return True
        else:
            print("You can't move right. You're at the right edge of the grid.")
            return False
    else:
        print("Invalid direction. Please use 'up', 'down', 'left', or 'right'.")
        return False

def checkHit():
    if my == y and mx == x:
        print("You Win!")
        return True
    return False

def printGrid():
    for i in range(5):
        for j in range(5):
            if Grid[i][j] == 'X':
                print(".", end=" ")
            else:
                print(Grid[i][j], end=" ")
        print()  

def printGridWithX():
    for i in range(5):
        for j in range(5):
            print(Grid[i][j], end=" ")
        print()

placeRandomX()
printGrid()
for i in range(10):
    while True:
        direction = input("Enter your move (up, down, left, right): ")
        moveCheck = movement(direction) 
        if moveCheck:
            break 
    if i == 9:
        print("You Lost!")
        printGridWithX()
        print(f"Current move count: {i + 1}")
        break
    printGrid()
    hit = checkHit()
    if hit:
        print(f"Current move count: {i + 1}")
        break
    print(f"Current move count: {i + 1}")