# how to use - basics Python
# Python 카멜케이스 선호 안함. snake_case(_) 사용
print('Hello World')

# Arr
food = ['pizza', 'chicken', 'burger', 'donut']

# for i (repeat)
print('\nfoods:')
for one in food:
    print(one)

# for else
for x in [1,2,3,4]:
    if x == 4:
        break
else:
    print('break안되고 for문 전부 돌면 여기 실행됨')

# if
isValid = 3 > 2
print('\nif,else:')
if isValid:
    print('True')
else:
    print('False')

# function / method
def fn_name(a,b):
    add = a+b
    return add

result = fn_name(1,3)
print('\n',result)