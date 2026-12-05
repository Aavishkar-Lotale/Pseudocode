CONSTANT ARRAYSIZE <- 5
DECLARE min, max, total, pos : INTEGER
DECLARE average : REAL

DECLARE arr : ARRAY[1:ARRAYSIZE] OF INTEGER
arr[1] <- 38
arr[2] <- 86
arr[3] <- 23
arr[4] <- 47
arr[5] <- 12

min <- arr[1]
max <- arr[1]
total <- arr[1]

FOR pos <- 2 TO ARRAYSIZE
    total <- total + arr[pos]

    IF arr[pos] < min THEN
        min <- arr[pos]
    ENDIF

    IF arr[pos] > max THEN
        max <- arr[pos]
    ENDIF
NEXT pos

average <- ROUND(total / ARRAYSIZE, 2)

OUTPUT "Min: ", min
OUTPUT "Max: ", max
OUTPUT "Total: ", total
OUTPUT "Average: ", average