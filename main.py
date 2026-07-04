class Student:
    def __init__(self):
        self.name = ""
        self.age = 0
        self.score = 0
    
    def input_student(self):
        self.name = input("학생이름: ")

        while True:
            try:
                self.age = int(input("학생나이: "))
                if 0>=self.age:
                    print("0이하는 입력이 불가능합니다")
                    continue
                break
            except ValueError:
                print("숫자만 입력해주세요")
        while True:
            try:
                self.score = int(input("학생점수: "))
                if 0> self.score or self.score > 100:
                    print("0~100 사이의 점수만 입력해주세요")
                    continue
                break
            except ValueError:
                print("숫자만 입력해주세요")


class Admin:
    def __init__(self):
        self.students = []

    def add_student(self):
        stu = Student()
        stu.input_student()
        self.students.append(stu)

    def search_student(self):
        name = input("찾을 학생을 입력: ")
        for s in self.students:
            if s.name == name:
                print(f"""
이름 : {s.name}
나이 : {s.age}
점수 : {s.score}
                """)
                return
        print("등록된 학생이 없습니다")      
    def delete_student(self):
        name = input("삭제할 학생입력: ")
        for s in self.students:
            if s.name ==name:
                self.students.remove(s)
                print(f"{name}학생의 정보가 삭제되었습니다")
                return
        print("등록된 학생이 아닙니다")
    def updata_student(self):
        name = input("수정할 학생입력: ")
        for s in self.students:
            if s.name == name:
                
                while True:
                    try:
                        score = int(input("수정할 점수입력: "))
                        if 0 > score or score > 100:
                            print("0~100 사이의 입력이 가능합니다")
                            continue
                        else:    
                            s.score =score
                            return
                    except ValueError:
                        print("숫자만 입력")
        print("등록된 학생이 아닙니다")
admin = Admin()
while True:
    print("""
1.학생추가   
2.학생조회
3.학생삭제
4.학생점수 수정
9.프로그램 종료
          """)
    try:
        menu = int(input("선택: "))

        if menu == 1:
            admin.add_student()
        elif menu ==2:
            admin.search_student()
        elif menu ==3:
            admin.delete_student()
        elif menu ==4:
            admin.updata_student()
        elif menu ==9:
            print("프로그램을 종료합니다")
            break
        else:
            print("잘못입력했습니다")
    except ValueError:
        print("숫자만 입력해주세요")