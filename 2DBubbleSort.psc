DECLARE arr : ARRAY[1:5, 1:2] OF INTEGER
DECLARE endIndex, tempCol1, tempCol2, n : INTEGER
DECLARE isSorted : BOOLEAN

//[22, 100]
//[91, 82]
//[50, 67]
//[34, 15]
//[4, 58]

arr[1, 1] <- 22
arr[1, 2] <- 100
arr[2, 1] <- 91
arr[2, 2] <- 82
arr[3, 1] <- 50
arr[3, 2] <- 67
arr[4, 1] <- 34
arr[4, 2] <- 15
arr[5, 1] <- 4
arr[5, 2] <- 58

isSorted <- FALSE
endIndex <- 4


WHILE isSorted = FALSE DO
    isSorted <- TRUE

    FOR n <- 1 TO endIndex

        IF arr[n, 1] > arr[n + 1, 1] THEN
            isSorted <- FALSE

            tempCol1 <- arr[n, 1]
            arr[n, 1] <- arr[n + 1, 1]
            arr[n + 1, 1] <- tempCol1

            tempCol2 <- arr[n, 2]
            arr[n, 2] <- arr[n + 1, 2]
            arr[n + 1, 2] <- tempCol2
        ENDIF

    NEXT n
    
    endIndex <- endIndex - 1
ENDWHILE

FOR n <- 1 TO 5
    OUTPUT arr[n, 1], " | ", arr[n, 2]
NEXT n