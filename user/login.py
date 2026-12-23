from user.user import User
from user.user_db import load_users
from log.log import *


def login(): #014
    for retry in range(1, 4):
        user_id = input("아이디를 입력하세요: ")
        user_pw = input("비밀번호를 입력하세요: ")

        user_list = load_users()
        found = False
        for user in user_list:
            if user["name"] == user_id and user["password"] == user_pw:
                msg = f"{user_id}님 로그인 성공!"
                print(msg)
                log_record(msg)
                found = True
                return True


        if found == False:
            msg = f"아이디 또는 비밀번호가 틀렸습니다. ({retry}/3)"
            print(msg)
            log_record(msg + f" id : {user_id}")

    msg = "로그인 3회 실패로 종료합니다."
    print(msg)
    log_record(msg)
    return False