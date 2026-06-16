import sys

from data import players

from reports.dungeon_report import display_players, show_leaderboard
from utils.item_untils import open_treasure_chest, buy_item
from utils.battle_untils import fight_monster


def main():
    records = players.player_records

    while True:
        print("\n===== RIKKEI DUNGEON - PYTHON MODULE ADVENTURE =====")
        print(" 1. Hiển thị danh sách người chơi")
        print(" 2. Mở rương báu ngẫu nhiên")
        print(" 3. Mua vật phẩm trong cửa hàng")
        print(" 4. Chiến đấu với quái vật")
        print(" 5. Xem bảng xếp hạng người chơi")
        print(" 6. Thoát chương trình")
        print("====================================================")

        choice = input("Chọn chức năng (1-6): ")

        if choice == "1":
            display_players(records)
        elif choice == "2":
            open_treasure_chest(records)
        elif choice == "3":
            buy_item(records)
        elif choice == "4":
            fight_monster(records)
        elif choice == "5":
            show_leaderboard(records)
        elif choice == "6":
            print("Cảm ơn bạn đã tham gia Rikkei Dungeon!")
            sys.exit()
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 6.")


if __name__ == "__main__":
    main()
