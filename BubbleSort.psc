DECLARE SortingArray: ARRAY [1:10] OF INTEGER
DECLARE i,j: INTEGER

SortingArray[1] <- 5
SortingArray[2] <- 3
SortingArray[3] <- 8
SortingArray[4] <- 1
SortingArray[5] <- 4
SortingArray[6] <- 7
SortingArray[7] <- 2
SortingArray[8] <- 6
SortingArray[9] <- 9
SortingArray[10] <- 10

//FOR i<- 1 TO 10 
//    OUTPUT SortingArray[i]
//NEXT i

FOR i<- 1 TO 10 
    FOR j<- 1 TO 10 - i 
        IF SortingArray[j] > SortingArray[j + 1] THEN
            DECLARE temp: INTEGER
            temp <- SortingArray[j]
            SortingArray[j] <- SortingArray[j + 1]
            SortingArray[j + 1] <- temp
        ENDIF
    NEXT j
NEXT i

FOR i<- 1 TO 10 
    OUTPUT SortingArray[i]
NEXT i