import random
import itertools
from datetime import datetime, timedelta

teams = [
    "Разгонова", "ИВТ2", "ФИЗ-ТЕХ", "Донецк",
    "Харцызск", "Макеевка", "Ростов", "Python",
    "ДНР", "Задание16", "ИВТ1", "ИВТ3",
    "ИВТ4", "ИВТ5", "ДОНГУ", "333"
]

random.shuffle(teams)

groups = []
for i in range(0, 16, 4):
    groups.append(teams[i:i+4])

print("=" * 60)
print("ГРУППОВОЙ ЭТАП")
print("=" * 60)

for group_num, group in enumerate(groups, 1):
    print(f"\nГруппа {group_num}:")
    for team in group:
        print(f"  {team}")

matches = []

for group in groups:
    for team1, team2 in itertools.combinations(group, 2):
        matches.append((team1, team2))
        matches.append((team2, team1))

random.shuffle(matches)

start_date = datetime(2026, 9, 14, 22, 45)

print("\n" + "=" * 60)
print("КАЛЕНДАРЬ ИГР")
print("=" * 60)

for i, (team1, team2) in enumerate(matches):
    game_date = start_date + timedelta(weeks=2 * i)
    print(f"{game_date.strftime('%d/%m/%Y, %H:%M')} : {team1} - {team2}")