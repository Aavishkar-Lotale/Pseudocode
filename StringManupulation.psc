DECLARE x : STRING

x <- "Hello World!"

OUTPUT x
OUTPUT "Length of the string: " , LENGTH(x)//Space is also counted as a character
OUTPUT "Uppercase: " , UCASE(x)
OUTPUT "Lowercase: " , LCASE(x)
OUTPUT "Substring (1, 5): " , SUBSTRING(x, 1, 5)