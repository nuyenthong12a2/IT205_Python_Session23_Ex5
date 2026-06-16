def find_player(records,player_id):
    """Tìm kiếm người chơi và trả về vị trí ,nếu không có trả về -1
    """
    search_id = player_id .strip().upper()
    for i ,player in enumerate(records):
        if player["player_id"].upper() == search_id:
            return i
        return -1
        