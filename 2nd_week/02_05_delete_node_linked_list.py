class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


node = Node(3)


# print(node.data, node.next)

class LinkedList:
    def __init__(self, value):
        self.head = Node(value)

    # LinkedList 의 가장 끝에 있는 노드에 새로운 노드를 연결해줘
    def append(self, value):
        cur = self.head
        while cur.next is not None:
            cur = cur.next
        cur.next = Node(value)

    # linked_list 에서 자장한 head를 따라가면서 현재 노드들을 모두 출력해주는 함수
    def print_all(self):
        cur = self.head
        while cur is not None:
            print(cur.data)
            cur = cur.next

    def get_node(self, index):
        cur = self.head
        cur_index = 0

        while cur_index != index:
            cur = cur.next
            cur_index += 1

        return cur

    def add_node(self, index, value):
        print('index 위치에 value 가진 Node 를 추가해주세요')
        # 내가 푼거
        # if index == 0:
        #     cur_node = self.get_node(index)
        #     self.head = Node(value)
        #     self.head.next = cur_node
        # else:
        #     prev_node = self.get_node(index - 1)
        #     temp_node = prev_node.next
        #     prev_node.next = Node(value)
        #     prev_node.next.next = temp_node

        # 강사
        new_node = Node(value)
        if index == 0:
            new_node.next = self.head
            self.head = new_node
            return

        prev_node = self.get_node(index - 1)
        next_node = prev_node.next
        prev_node.next = new_node
        new_node.next = next_node

    def delete_node(self, index):
        if  index == 0:
            self.head = self.head.next
            return

        prev_node = self.get_node(index - 1)
        index_node = self.get_node(index)

        prev_node.next = index_node.next


linked_list = LinkedList(5)
print(linked_list.head.data)

linked_list.append(12)
linked_list.append(8)
linked_list.print_all()

print('get_node:', linked_list.get_node(2).data)
linked_list.add_node(2, 99)
linked_list.print_all()

# 현재 상태
# head
# cur
# [5] -> [3] -> [7] -> [6] -> [8] -> None

# head
#                            cur
# [5] > [3] -> [7] -> [6] -> [8] -> None

# cur = head
# cur = cur.next
