import json


class User(): #012
    #생성자
    def __init__(self, name, password):
        self.name = name
        self.password = password

    #딕셔너리로 변환 json.dump 입력용, c 라면 procted 로 외부접근 차단 할텐데...
    def to_dict(self):
        return { "name": self.name, "password": self.password }

    #json string 변환 함수.
    def to_json(self):
        return json.dumps(self.to_dict())
    