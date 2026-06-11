#TRY
try:
    a=int(input("enter the number"))
    b=int(input("enter the number"))
    if b==0:
        raise Exception("zero venummmmmmm")
    c=a+b
    d=a-b
    print(c,d,e)
except Exception as e:
    print(e)


#assert
    balance=int(input("enter balance amt"))
    assert balance>0,"balance should be greater than zero"
    print("transaction.......")

#return fun gets more precidency
def test_flow(): 
    try:
        return "from try"
    finally:
        return "from finally"

print(test_flow())
