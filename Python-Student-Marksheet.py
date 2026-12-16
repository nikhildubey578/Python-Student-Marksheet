# Student marksheet using F-string and E-scape Secquence


name=input("Enter the student name:")

Python=float(input("Enter your Python mark:"))
Java=float(input("Enter your Java marks:"))
Dbms=float(input("Enter your DBMS marks:"))

Total=Python+Java+Dbms
percentage=(Total/300)*100

print("\n---------Student marksheet-------------")


# using F-string
'''
print(f" student name :{name}")
print(f"Python marks :{Python}")
print(f"Java marks :{Java}")
print(f"DBMS marks :{Dbms}")
print(f"Total marks :{Total}")
print(f"percentage:{percentage}")
'''
#from Escape Sequences
print(f"student name :{name}\n Python marks:{Python}\n Java marks:{Java}\n DBMS marks:{Dbms}\n Total marks :{Total}\n percentage:{percentage}")
