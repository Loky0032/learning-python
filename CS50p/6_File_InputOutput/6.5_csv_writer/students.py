import csv

name = input("waht is your name? ") 
type = input("what is your type? ")

with open ("students.csv" , "a") as f : 
    writer = csv.writer(f)                              # la variabile " writer"  ci permette dei scrivere i dat inel file (students.csv) 
    writer.writerow([name , type])

    