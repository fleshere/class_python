from datetime import datetime

LOG_FILE = "log/log.txt"
LOG_ERROR_FILE = "log/log_error.txt"

def log_record(message):
    str_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.writelines(f"{str_now} : {message} \n")


def log_record_error(message):
    str_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_ERROR_FILE, 'a+', encoding='utf-8') as f:
        f.writelines(f"{str_now} : {message} \n")
