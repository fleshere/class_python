import json
from user.user import User
from log.log import log_record_error

USERS_DB_FILE = "user.json"

def add_user(user: User): #013
    users = load_users()
    users.append(user.to_dict())
    with open(USERS_DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(users, f)

def load_users(): #013
    try:
        with open(USERS_DB_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)


    except FileNotFoundError as e:
        log_record_error(e)
        print(f"{USERS_DB_FILE}을 찾지 못하였습니다.")
        return[]


    
