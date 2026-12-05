DECLARE file, line: STRING
DECLARE i: INTEGER

file <- "file.txt"
line <- ""

OPENFILE file FOR WRITE
FOR i <- 1 TO 10
    line <- "*"
    WRITEFILE file, line
NEXT i
CLOSEFILE file

OPENFILE file FOR READ
FOR i <- 1 TO 10
    READFILE file, line
    OUTPUT line
NEXT i
CLOSEFILE file