# 공간복잡도가 N제곱형태로 늘어나는거 아니면 대부분 시간복잡도 신경을 더써라.공간복잡도
# 공간복잡도- 입력크기 비례해서 메모리 얼마나 더 먹냐. 시간복잡도 - CPU얼마나 더먹냐
# 강사 -> 내용이랑 흐름은 같은데 좀 더 디테일하더라
def find_max_occurred_alphabet(string):
    alphabet_occurrence_array = find_alphabet_occurrence_array(string)

    max_occurrence = 0
    max_alphabet_index = 0

    for index in range(len(alphabet_occurrence_array)):
        alphabet_occurrence = alphabet_occurrence_array[index]

        if  alphabet_occurrence > max_occurrence:
            max_occurrence = alphabet_occurrence
            max_alphabet_index = index

    return chr(max_alphabet_index + ord('a'))

def find_alphabet_occurrence_array(string):
    alphabet_occurrence_array = [0] * 26;
    for char in string:
        if not char.isalpha():
            continue
        arr_index = ord(char) - ord('a')
        alphabet_occurrence_array[arr_index] += 1

    return alphabet_occurrence_array

# 내 정답
# def find_max_occurred_alphabet(string):
#     # 이 부분을 채워보세요!
#     arr = [0] * 26
#     for ch in string:
#         if ch.isalpha():
#             arr[ord(ch)-97] += 1
#
#
#     max_val = arr[0]
#     index = 0
#     for i in range(len(arr)):
#         val  = arr[i]
#
#         if val > max_val:
#             max_val = val
#             index = i
#
#     return chr(index+ 97)


result = find_max_occurred_alphabet
print("정답 = i 현재 풀이 값 =", result("hello my name is dingcodingco"))
print("정답 = e 현재 풀이 값 =", result("we love algorithm"))
print("정답 = b 현재 풀이 값 =", result("best of best youtube"))
