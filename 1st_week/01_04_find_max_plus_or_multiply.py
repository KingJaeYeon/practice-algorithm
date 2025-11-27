def find_max_plus_or_multiply(array):
    # 이 부분을 채워보세요!
    max_num = 0
    for element in array:
        plus_value = max_num + element
        multiply_value = max_num * element

        if plus_value > multiply_value:
            max_num = plus_value
        else:
            max_num = multiply_value
    return max_num

# 강사꺼 뭘해도 x 1 만 아니면 더크니까 
# def find_max_plus_or_multiply(array):
#     # 이 부분을 채워보세요!
#     plus_or_multiply_sum = 0
#     for number in array:
#         if number <= 1 or plus_or_multiply_sum <= 1:
#             plus_or_multiply_sum += number
#         else:
#             plus_or_multiply_sum *= number
#     return plus_or_multiply_sum

result = find_max_plus_or_multiply
print("정답 = 728 현재 풀이 값 =", result([0,3,5,6,1,2,4]))
print("정답 = 8820 현재 풀이 값 =", result([3,2,1,5,9,7,4]))
print("정답 = 270 현재 풀이 값 =", result([1,1,1,3,3,2,5]))