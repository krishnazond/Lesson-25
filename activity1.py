numbers1=[1,2,3,4,5]
numbers2=[10,11,12,13,14]
result=map(lambda x, y:x+y, numbers1, numbers2)
print("addition of two lists")
print(list(result))
nums=[1,2,3,4,5,6]

def sq(n):
    return n*n
square=list(map(sq,nums))
print("square of numbers in list")
print(square)