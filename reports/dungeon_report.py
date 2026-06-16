import operator # Standard module 2
from tabulate import tabulate # Third-party module

def display_players(records):
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return
        
    print("--- DANH SÁCH NGƯỜI CHƠI ---")
    for p in records:
        hp = p["hp"]
        if hp <= 0:
            status = "Đã gục ngã"
        elif hp < 50:
            status = "Nguy hiểm"
        elif hp < 100:
            status = "Ổn định"
        else:
            status = "Sung sức"
            
        print(f"{p['player_id']} | Tên: {p['name']} | HP: {p['hp']} | Mana: {p['mana']} | Gold: {p['gold']} | Level: {p['level']} | Trạng thái: {status}")
    print("-" * 30)

def show_leaderboard(records):
    if not records:
        print("Hệ thống chưa có dữ liệu người chơi.")
        return
        
   
    sorted_players = sorted(records, key=operator.itemgetter("level", "gold", "hp"), reverse=True)
    
    print("--- BẢNG XẾP HẠNG NGƯỜI CHƠI ---")
    
    
    table_data = []
    for idx, p in enumerate(sorted_players, 1):
        table_data.append([idx, p["name"], p["level"], p["gold"], p["hp"]])
        
    print(tabulate(table_data, headers=["Hạng", "Tên", "Level", "Gold", "HP"], tablefmt="grid"))
    print("-" * 32)