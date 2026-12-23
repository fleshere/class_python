
in_health = {
    "name": "해리 포터",
    "age": 17,
    "height": 165,
    "weight": 55,
    "blood_pressure": (110, 70),
    "activity_record": [8000, 7500, 9000, 10000, 7000]
}


#BMI
bmi = in_health["weight"] / ((in_health["height"] / 100) ** 2)
bmi = int(bmi * 10 + 0.5) / 10

match bmi:
    case b if b < 18.5:
        bmi_status = "저체중"
    case b if b < 25:
        bmi_status = "정상 체중"
    case b if b < 30:
        bmi_status = "과체중"
    case _:
        bmi_status = "비만"


#혈압
if in_health["blood_pressure"][1] < 80 :
    bp_status = f"이완기 < 80 "
    match in_health["blood_pressure"][0]:
        case bp if bp < 120:
            bp_status = "정상 혈압"
        case bp if bp >= 120 and bp < 130:
            bp_status = "고혈압 전단계"
        case _:
            bp_status = "고혈압 주의"
else:
    bp_status = "고혈압 주의"

#활동량
act_avg = int(sum( in_health['activity_record']) / len(in_health['activity_record']))



if act_avg >= 15000:
    act_status = "활동량 과도"
elif act_avg >= 7000:
    act_status = "활동량 충분"
else:
    act_status = "활동량 부족"


# 출력
print(f"{in_health['name']} ({in_health['age']}) 님의 건강 진단 결과:")
print(f"- BMI: {bmi} → {bmi_status}")
print(f"- 혈압: {in_health["blood_pressure"][0]:}/{in_health["blood_pressure"][0]:} → {bp_status}")
print(f"- 활동량: 평균 {act_avg}걸음 → {act_status}")