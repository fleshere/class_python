#for i in range(1,10):
#    for j in range(i):
#        print('*',end='')
#
#    print()
#
#flag = True
#while flag:
#    a = input('입력해라:');
#
#    if a =='1':
#        print('전진')
#
#    elif a == '2':
#        print('후진')
#
#    elif a == '0':
#        print('종료')
#        break
#    else:
#        print('없는 입력 다시 입력해라.')


#놀이공원 입장료 계산기 (변수 + 조건문)

#나이(age)와 회원 여부(is_member)가 주어질 때 입장료를 계산해 출력하세요.

#조건
#8세 미만 또는 65세 이상: 0원 (무료)
#그 외: 기본 10,000원
#단, 유료 대상이면서 is_member가 True면 20% 할인
#예시 입력
#python
#age = 25
#is_member = True
#예상 출력: 입장료는 8000원입니다.

# 회원 명부 {이름: 나이}
members = {
    "김민지": 6,       # 8세 미만 회원 (무료)
    "이영희": 25,      # 성인 회원 (20% 할인 -> 8000원)
    "박민수": 38,      # 성인 회원 (20% 할인 -> 8000원)
    "박철수": 70       # 65세 이상 회원 (무료)
}

while True:
    name, age = input("이름과 나이를 입력하세요 (예: 이영희 25): ").split()
    age = int(age)

    # 1. 회원 여부 판별
    is_member = False
    for i in members:
        if i == name and members[i] == age:
            is_member = True
            break

    # 2. 판별 결과를 바탕으로 요금 계산 
    if is_member:
        print('회원입니다.')
    else:
        print('비회원입니다.')

    if age < 8:
        print('8세 미만 입장료 무료입니다.')
    elif age >= 65:
        print('65세 이상 입장료 무료입니다.')
    else:
        if is_member:
            print('회원 입잘료 8000원')
        else:
            print('기본 요금 10000원입니다.')


        


