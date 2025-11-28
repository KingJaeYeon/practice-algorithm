class Person:
    def __init__(self, name_param):  # 파이썬의 생성자 함수
        self.name = name_param
        print('hihi im created', self, self.name)

    def talk(self):
        print('안녕하세요 저는 ',self.name,"입니다")

# 객체 생성
person_1 = Person("유재석")
person_1.talk()

person_2 = Person("박명수")
person_2.talk()
# 주소값 다름. 다른 존재라는거
