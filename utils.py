# =========================
# FORMAT TIME
# =========================
def format_time(seconds):

    minutes = seconds // 60

    remain_seconds = seconds % 60

    return f"{minutes:02}:{remain_seconds:02}"


# =========================
# ĐỔI NGƯỜI CHƠI
# =========================
def switch_player(current_player, player_x, player_o):

    if current_player == player_x:
        return player_o

    return player_x