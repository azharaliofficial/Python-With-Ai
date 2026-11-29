from array import array
# arr = array('i', [])
# x = int(input("Enter a Number: "))
# print(f'enter {x} numbers')
# for i in range(x):
#     n = int(input())
#     arr.append(n)
# print(arr)   

# num = array('i' ,[-23 , 32 ,34, 54, 54 ,5 ])
# print(num.buffer_info())
# address , length = num.buffer_info()
# print(address)
# print(length)

# Task 01
# arr = array('i' , [10 , 20 ,30 ,40 ,50 ])
# print(arr[0] , arr[3])
# print(arr.index(50))
# arr.remove(20)
# print(arr[1])
# arr.remove(arr[0])
# print(arr[0])

# for i in range(len(arr)):
#     print(i , arr[i])

# f = array('f' , [ 3.4 , 3.5 , 5.6 , 6.6 , 8.9 , 9.9 , 9.9 , 99.9 , 9.9])
# address , length = f.buffer_info()
# print(length)
# print(address)
# print(f.itemsize)


# arr = array('i' , [ 5 , 10 ,15 ,20 ])
# total = 0 
# for i in arr:
#     total = total + i 
# print(total)    


minus =array('i'  , [3, -7, 12, -1, 8])
for value in minus:
    if value<0:
        print(value)

arr = array('I' , [45, 12, 89, 33])
biggest = arr[0]
for value in arr:
    if value>biggest:
        biggest= value
print(biggest)