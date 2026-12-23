moves = [
    {"name": "몸통 박치기", "energy": 0, "damage": 800},
    {"name": "크게 할퀴기", "energy": -50, "damage": 1000},
    {"name": "강력한 공격", "energy": -130, "damage": 2000},
    {"name": "휴식", "energy": 90, "damage": 0},
]

# 강력한 공격을 제외한 기본 행동 3종
base_moves = [0, 1, 3]

best_sequence_1 = None
max_damage = -1
best_energy_1 = 0

best_sequence_2 = None
best_damage_2 = 0
max_energy = -1

# strong_attack_pos: 강력한 공격 위치 (0~7), strong_attack_pos == 8은 강력한 공격 사용하지 않는경우.
for strong_attack_pos in range(0, 9):
    if strong_attack_pos == 8:
        limit = 3**8
    else:
        limit = 3**7

    for code in range(limit):
        tmp = code
        energy = 100
        damage = 0
        seq = []
        valid = True

        for turn in range(8):
            if turn == strong_attack_pos:
                move_idx = 2
            else:
                move_idx = base_moves[tmp % 3]
                tmp //= 3

            energy += moves[move_idx]["energy"]
            if turn > strong_attack_pos: #강력한 공격 패널티.
                energy -= 30            

            if energy < 0:
                valid = False
                break

            damage += moves[move_idx]["damage"]
            seq.append(moves[move_idx]["name"])

        if not valid:
            continue

        # 문제 3-1: 최대 피해량
        if damage > max_damage:
            max_damage = damage
            best_sequence_1 = seq
            best_energy_1 = energy

        # 문제 3-2: 상대 체력 45000 이하(피해량 5000 이상) 중 최대 기력
        if damage >= 5000 and energy > max_energy:
            max_energy = energy
            best_sequence_2 = seq
            best_damage_2 = damage

print("문제 3-1: 최적 체력 감소")
print(f"행동 조합 : {best_sequence_1}")
print(f"최종 상대 체력 : {50000 - max_damage}")
print(f"최종 남은 기력 : {best_energy_1}")
print()
print("문제 3-2: 최적 기력")
print(f"행동 조합 : {best_sequence_2}")
print(f"최종 상대 체력 : {50000 - best_damage_2}")
print(f"최종 남은 기력 : {max_energy}")


