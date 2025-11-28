import math
from math import frexp


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self, value):
        self.head = Node(value)

    def append(self, value):
        cur = self.head
        while cur.next is not None:
            cur = cur.next
        cur.next = Node(value)


#     내가 적은 정답
#     def get_result(self):
#         cur = self.head
#         arr = []
#         while cur is not None:
#             arr.append(cur.data)
#             cur = cur.next
#
#         result_sum = 0
#         for i in range(len(arr)):
#             result_sum += arr[i] * math.pow(10, len(arr) -1 - i)
#
#         return result_sum
#
#
# def get_linked_list_sum(linked_list_1, linked_list_2):
#     return int(linked_list_2.get_result() + linked_list_1.get_result())

# 강사
def get_single_linked_list_sum(linked_list):
    sum = 0
    cur = linked_list.head
    while cur is not None:
        sum = sum * 10 + cur.data

    return sum


def get_linked_list_sum(linked_list_1, linked_list_2):
    sum_1 = get_single_linked_list_sum(linked_list_1)
    sum_2 = get_single_linked_list_sum(linked_list_2)

    return sum_1 + sum_2


linked_list_1 = LinkedList(6)
linked_list_1.append(7)
linked_list_1.append(8)

linked_list_2 = LinkedList(3)
linked_list_2.append(5)
linked_list_2.append(4)

print(get_linked_list_sum(linked_list_1, linked_list_2))
