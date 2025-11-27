# 시간 복잡도 - 입력크기에 따라 시간을 얼마나 쓰냐. 공간보다는 시간복잡도 더 신경써라
# 중첩반복문으로 만들면 같은 리턴값이 나와도 n승만큼 더걸린다.
def find_max_num(array):
    result = array[0]
    for num in array:
        if num > result:
            result = num
    return result


print("정답 = 6 / 현재 풀이 값 = ", find_max_num([3, 5, 6, 1, 2, 4]))
print("정답 = 6 / 현재 풀이 값 = ", find_max_num([6, 6, 6]))
print("정답 = 1888 / 현재 풀이 값 = ", find_max_num([6, 9, 2, 7, 1888]))
