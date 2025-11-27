input = 20


# 소수는 자기 자신과 1외 에는 아무것도 나눌 수 없다.
# N의 제곱근보다 크지않은 어떤 소수로도 나누어 떨어지지 않는다. i * i <= n
def find_prime_list_under_number(number):
    prime_list = []

    # 2~20까지 찾아서 이것들이 소수인가? 소수면 list에 넣어라
    for n in range(2, number + 1):
        for i in prime_list:
            if i * i <= n and n % i == 0:
                break
        else:
            prime_list.append(n)
    return prime_list


result = find_prime_list_under_number(input)
print("정답: [2, 3, 5, 7, 11, 13, 17, 19] 현재 풀이 값 =", result)
