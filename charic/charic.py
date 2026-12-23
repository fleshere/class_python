from log.log import log_record_error

class Interface(): #008
    def __init__(self):
        self.damagelist = None
    def _1st_skill(self):
        pass
    def _2nd_skill(self):
        pass
    def _3rd_skill(self):
        pass


def ini_read(charic): #006 #010
    try:
        with open(f"charic/{charic}.ini", 'r', encoding='utf-8') as f:
            damage = f.read().splitlines()
        return damage #리스트가 반환됨.
    except FileNotFoundError as e:
        log_record_error(e) 
        with open(f"charic/{charic}.ini", 'w', encoding='utf-8') as f:
            for i in range(3):
                f.write('0\n')
        return [0, 0, 0]


class DemonAvenger(Interface):
    def __init__(self): #006j
        self.name = 'DemonAvenger'
        self.damagelist = ini_read(self.name)
    
    def _1st_skill(self):
        for i in range(2):
            print(f"데미지 {self.damagelist[0]}")

    def _2nd_skill(self):
        for i in range(3):
            print(f"데미지 {self.damagelist[1]}")

    def _3rd_skill(self):
        for i in range(4):
            print(f"데미지 {self.damagelist[2]}")


class Lete(Interface): #011
    def __init__(self): #006
        self.name = 'Lete'
        self.damagelist = ini_read(self.name)

    def _1st_skill(self):
        for i in range(2):
            print(f"데미지 {self.damagelist[0]}")
    
    def _2nd_skill(self):
        for i in range(3):
            print(f"데미지 {self.damagelist[1]}")

    def _3rd_skill(self): #009
        for i in range(4):
            print(f"데미지 {self.damagelist[2]}")


class Len(Interface):
    def __init__(self): #006
        self.name = 'Len'
        self.damagelist = ini_read(self.name)

    def _1st_skill(self):
        for i in range(2):
            print(f"데미지 {self.damagelist[0]}")
    
    def _2nd_skill(self):
        for i in range(3):
            print(f"데미지 {self.damagelist[1]}")

    def _3rd_skill(self): #009
        for i in range(4):
            print(f"데미지 {self.damagelist[2]}")


class Arch(Interface): #017
    def __init__(self): 
        self.name = 'Arch'
        self.damagelist = ini_read(self.name)

    def _1st_skill(self):
        for i in range(2):
            print(f"데미지 {self.damagelist[0]}")
    
    def _2nd_skill(self):
        for i in range(3):
            print(f"데미지 {self.damagelist[1]}")

    def _3rd_skill(self): #009
        for i in range(4):
            print(f"데미지 {self.damagelist[2]}")