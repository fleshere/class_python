from charic.charic import *
from log.log import *
from user.login import login
from user.signup import signup

#회원가입, db 값 추가 함수.

#000



db =  {"junee" : "1234"}
#키 아이디 값은 비번




#004
# def login():
#     while True:
#         user_id = input("아이디를 입력하세요: ")
#         user_pw = input("비밀번호를 입력하세요: ")

#         if user_id in db and db[user_id] == user_pw:
#             msg = f"{user_id}님 로그인 성공!"
#             print(msg)
#             log_record(msg)
#             return True
#         else:
#             msg = "아이디 또는 비밀번호가 틀렸습니다. 다시 시도하세요."
#             print(msg)
#             log_record(msg + f" id / pass : {user_id} / {user_pw}")
#             return False

def auth_menu(): #016
    while True:
        try:
            i = int(input("선택하세요. 1. 가입 / 2. 로그인 / 3. 종료: "))
        
        except ValueError:
            print("입력은 1과 2 그리고 3만 받습니다.")
            continue

        
        if i == 1:
            signup()        #가입 끝나면 메뉴로 다시 돌아감
        elif i == 2:
            return login()   #성공 True, 3회 실패 False
        elif i == 3:
            return False     # 종료
        else:                # 4 같은 정상적 int 값이 들어올 경우 처리
            print("입력은 1, 2, 3만 받습니다.")


def choice(): #005
    while True:
        i = input("캐릭터를 선택해주세요: ")
        if i == '데몬어벤져':
            log_record("데몬어벤져 캐릭터 생성")
            return DemonAvenger()
        elif i == '레테':
            log_record("레테 캐릭터 생성")
            return Lete()
        elif i == '렌':
            log_record("렌 캐릭터 생성")
            return Len()
        elif i == '아크': #017
            log_record("아크 캐릭터 생성")
            return Arch()
        else:
            log_record(f"잘못된 캐릭터 입니다. 캐릭터명:{i} ")
            print("잘못된 캐릭터 입니다. 다시입력해라.\n")


def main(): #002 

    if auth_menu() == False: #016
        return False

    charic = choice()

    while True: #003
        print("입력을 해주세요.") #001
        i = input()
        log_record(f"input({i})")

        msg = ""
        if i == '1':
            msg = "전진"
            print(msg)
            log_record(msg)
        elif i == '2':
            msg = "후진"
            print(msg)
            log_record(msg)
        elif i == '3':
            msg = "점프"
            print(msg)
            log_record(msg)
        elif i == '4':
            msg = "하단 점프"
            print(msg)
            log_record(msg)
        elif i == '5':
            msg = "공격"
            print(msg)
            log_record(msg)

        elif i == 'q': #005
            log_record("스킬1 사용")
            charic._1st_skill()
        elif i == 'w':
            log_record("스킬2 사용")
            charic._2nd_skill()
        elif i == 'e':
            log_record("스킬3 사용")
            charic._3rd_skill()

        elif i == 'c':
            msg = "종료"
            print(msg)
            log_record(msg)
            return False



if __name__ == '__main__': #002 시행 구문
    flag = True #003
    while flag :
        flag = main()# 실행구문에 함수를 물려서 처음 보는 코드를 함수를 추적하여 파악한다.

    print('게임을 종료합니다.') #003