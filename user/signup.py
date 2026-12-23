from user.user import User
from user.user_db import add_user, load_users
from log.log import log_record


def signup(): #015
    while True:
        user_id = input("아이디를 입력하세요: ")
        user_pw = input("비밀번호를 입력하세요: ")

        user_list = load_users()
        is_dup = False
        for user in user_list:
            if user["name"] == user_id:
                is_dup = True
                break

        if is_dup:
            print("이미 있는 아이디입니다. 다시 입력하세요.")
            continue

        print(f"id : {user_id} / password : {user_pw}")

        try:
            i = int(input("위 입력이 맞습니까? 1. 확인 / 2. 다시입력 / 3. 취소: "))
        except ValueError:
            print("입력은 1, 2, 3만 받습니다.")
            continue

        if i == 1:
            new_user = User(user_id, user_pw)
            add_user(new_user)
            msg = f"{user_id}님 회원가입 성공!"
            print(msg)
            log_record(msg)
            return True
        elif i == 2:
            continue
        elif i == 3:
            return False
        else:
            print("입력은 1, 2, 3만 받습니다.")
        