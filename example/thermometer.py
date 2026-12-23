temp_list = [
    12.0, 12.5, 9.5, 9.0, 9.8, 15.0, 20.0, 26.0, 27.0, 29.0, 
    48.0, 50.5, 51.0, 49.0, 47.5, 45.0, 44.0, 35.0, 29.0, 22.0, 
    25.0, 26.0, 26.0, 26.5
]



# 4개 유형별 인덱스 저장용 빈 리스트 준비
high_temp  = []
low_temp   = []
rapid_up   = []
rapid_down = []

# 이상 조건에 맞는 인덱스 수집. 0 ~ 23 <- 주의
for i in range(24):
    cur_temp = temp_list[i]

    if cur_temp >= 50.0:
        high_temp.append(i)
    elif cur_temp <= 10.0:
        low_temp.append(i)

    if i < 23 :
        diff = temp_list[i + 1] - cur_temp

        if diff >= 5.0:
            rapid_up.append(i)
        elif diff <= -5.0:
            rapid_down.append(i)

# 출력 문구, 인덱스 리스트, 끝 시간 보정값 처리

for mode in range(4):
    match mode:
        case 0:
            target = high_temp
            label = "이상한 온도 - 너무 높은 온도"
            offset = 0
        case 1:
            target = low_temp
            label = "이상한 온도 - 너무 낮은 온도"
            offset = 0
        case 2:
            target = rapid_up
            label = "이상한 온도 변화 - 너무 급격히 높아짐"
            offset = 1
        case 3:
            target = rapid_down
            label = "이상한 온도 변화 - 너무 급격히 낮아짐"
            offset = 1

    if len(target) == 0:
        continue

    start = target[0]
    end = target[0]

    for i in range(1, len(target)):
        cur = target[i]
        if cur == end + 1:
            end = cur
        else:
            print(f"{label}: {start + 1}시 - {end + 1 + offset}시")
            start = cur
            end = cur

    #마지막 연속 강제 출력.
    print(f"{label}: {start + 1}시 - {end + 1 + offset}시")



