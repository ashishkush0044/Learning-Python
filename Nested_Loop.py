# Multiple Table :- 1 to 5.
"""
1 x 1 = 1
1 x 2 = 2
..
..
1 x 10 = 10
.................
2 x 1 = 2
2 x 2 = 4
..
..
2 x 10 = 20
.................
.................
5 x 1 = 5
5 x 2 = 10
..
..
5 x 10 = 50
.................
"""
'''
for i in range(1,6):
    for j in range(1,11):
        print(i," x " ,j," = ",i*j)
    print("-"*15)
'''
# Star Pattern :-
""" 
*
* *
* * *
* * * *
* * * * *
"""
for row in range(1,6):
    for col in range(1,row+1):
        print("*",end=" ")
    print()
