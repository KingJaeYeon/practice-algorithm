# 빅오 - 별건없고 하던대로 빠른리턴 쳐라. 최악의 경우 N만큼 걸리고 빨리 리턴치면 좋은거고
# 빅오메가 - 최상의 경우 성능
def is_number_exist(number, array):
    # 이 부분을 채워보세요!
    for element in array:
        if element == number:
            return True
    return False


result = is_number_exist
print("정답 = True 현재 풀이 값 =", result(3, [3,5,6,1,2,4]))
print("정답 = Flase 현재 풀이 값 =", result(7, [6,6,6]))
print("정답 = True 현재 풀이 값 =", result(2, [6,9,2,7,1888]))