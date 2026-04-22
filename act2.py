try:
    n1, n2 = eval(input("enter 2 numbers separated by a comma"))
    r = n1 / n2
    print("result is ",r)
     
except ZeroDivisionError:
    print("divsion by 0 is error")
except SyntaxError:
    print("comma is missing. enter number separated comma like this 1,2")
except:
    print("wrong input")
else:
    print("no exceptions")  
finally:       
    print("this will execute no matter what") 

