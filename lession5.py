import logging

logging.basicConfig(
    filename="fantasy_league.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

players = [
    {"player_id": "T101", "name": "Faker", "market_value": 5000, "fan_tokens": 1500, "match_points": 0, "form_multiplier": 1.0},
    {"player_id": "GEN01", "name": "Chovy", "market_value": 4800, "fan_tokens": 800, "match_points": 500, "form_multiplier": 1.2},
    {"player_id": "DRX01", "name": "Deft", "market_value": 3000, "fan_tokens": 0, "match_points": 0, "form_multiplier": 0.8}
]

def find_player_by_id(players: list, player_id: str) -> int:
    """Tìm index của tuyển thủ theo ID"""
    player_id = player_id.strip().upper()
    for i, p in enumerate(players):
        if p.get("player_id", "").upper() == player_id:
            return i
    return -1

def display_market(players: list) -> None:
    """Hiển thị sàn giao dịch tuyển thủ"""
    if not players:
        print("Sàn giao dịch hiện chưa có tuyển thủ nào.")
        return
    print("--- SÀN GIAO DỊCH TUYỂN THỦ ---")
    print("ID | Tên tuyển thủ | Giá trị thị trường | Fan Token | Điểm trận | Hệ số | Trạng thái đầu tư")
    print("------------------------------------------------------------------------------------------------")
    for p in players:
        fan_tokens = p.get("fan_tokens", 0)
        if fan_tokens == 0:
            status = "Chưa có người đầu tư"
        elif fan_tokens <= 1000:
            status = "Đang thu hút"
        else:
            status = "Tuyển thủ Hot"
        print(f"{p.get('player_id','Unknown'):<7}| {p.get('name','Unknown'):<12}| {p.get('market_value',0):<18}| "
              f"{fan_tokens:<10}| {p.get('match_points',0):<10}| {p.get('form_multiplier',1.0):<5}| {status}")
    logging.info("User viewed the player market.")

def invest_tokens(players: list) -> None:
    """Đầu tư Fan Token"""
    print("--- ĐẦU TƯ FAN TOKEN ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    idx = find_player_by_id(players, player_id)
    if idx == -1:
        print("Không tìm thấy tuyển thủ!")
        logging.warning(f"Invest failed - Player {player_id} not found")
        return
    while True:
        try:
            amount = int(input("Nhập số token muốn đầu tư: "))
            if amount <= 0:
                print("Số token phải là số nguyên dương. Vui lòng nhập lại.")
                logging.warning("Invalid token input while investing")
                continue
            players[idx]["fan_tokens"] += amount
            print(f"Thành công: Đã đầu tư {amount} token vào tuyển thủ {player_id}.")
            print(f"Số Fan Token hiện tại của {players[idx]['name']}: {players[idx]['fan_tokens']}")
            logging.info(f"Invested {amount} tokens into {player_id}")
            break
        except ValueError:
            print("Số token phải là số nguyên dương. Vui lòng nhập lại.")
            logging.warning("Invalid token input while investing")

def withdraw_tokens(players: list) -> None:
    """Rút vốn Fan Token"""
    print("--- RÚT VỐN FAN TOKEN ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    idx = find_player_by_id(players, player_id)
    if idx == -1:
        print("Không tìm thấy tuyển thủ!")
        return
    current_tokens = players[idx]["fan_tokens"]
    try:
        amount = int(input("Nhập số token muốn rút: "))
        if amount > current_tokens:
            print("Không thể rút. Số token muốn rút vượt quá số Fan Token hiện có.")
            print(f"Fan Token hiện có của {players[idx]['name']}: {current_tokens}")
            logging.warning("Withdraw failed - Amount exceeds current fan tokens")
            return
        fee = amount * 0.1
        actual_received = amount - fee
        players[idx]["fan_tokens"] -= amount
        print(f"Thành công: Đã rút {amount} token khỏi tuyển thủ {player_id}.")
        print(f"Phí giao dịch 10%: {fee} token")
        print(f"Số token thực nhận về ví: {actual_received} token")
        print(f"Fan Token còn lại của {players[idx]['name']}: {players[idx]['fan_tokens']}")
        logging.info(f"Withdrawn {amount} tokens from {player_id}. Actual received: {actual_received}")
    except ValueError:
        print("Số token phải là số nguyên dương.")
        logging.warning("Invalid token input while withdrawing")

def update_form(players: list) -> None:
    """Cập nhật hệ số phong độ"""
    print("--- CẬP NHẬT HỆ SỐ PHONG ĐỘ ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    idx = find_player_by_id(players, player_id)
    if idx == -1:
        print("Không tìm thấy tuyển thủ!")
        return
    while True:
        try:
            new_form = float(input("Nhập hệ số phong độ mới (0.5 - 2.5): "))
            if not 0.5 <= new_form <= 2.5:
                print("Hệ số phong độ chỉ được nằm trong khoảng 0.5 đến 2.5.")
                continue
            players[idx]["form_multiplier"] = new_form
            print(f"Thành công: Đã cập nhật hệ số phong độ cho {players[idx]['name']}.")
            print(f"Hệ số mới: x{new_form}")
            logging.info(f"Updated form multiplier for {player_id} to {new_form}")
            break
        except ValueError:
            print("Hệ số phong độ phải là số thực. Vui lòng nhập lại.")

def calculate_match_points(players: list) -> None:
    """Chấm điểm sau trận đấu"""
    print("--- CHẤM ĐIỂM SAU TRẬN ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    idx = find_player_by_id(players, player_id)
    if idx == -1:
        print("Không tìm thấy tuyển thủ!")
        return
    try:
        base_points = float(input("Nhập điểm gốc của trận đấu: "))
        earned_points = base_points * players[idx]["form_multiplier"]
        players[idx]["match_points"] += earned_points
        print(f">> Tuyển thủ {players[idx]['name']} nhận được {earned_points} điểm (Hệ số x{players[idx]['form_multiplier']}).")
        print(f"Tổng điểm: {players[idx]['match_points']}")
        logging.info(f"Added {earned_points} match points to {player_id}")
    except ValueError:
        print("Điểm gốc phải là số.")
        logging.warning("Invalid base points input")

def main():
    while True:
        print("===== HỆ THỐNG RIKKEI ESPORTS FANTASY =====")
        print("1. Xem Sàn Giao Dịch Tuyển Thủ")
        print("2. Đầu tư Fan Token")
        print("3. Rút vốn (Hoàn trả Token)")
        print("4. Biến động phong độ (Cập nhật hệ số)")
        print("5. Chấm điểm sau trận đấu")
        print("6. Thoát hệ thống")
        print("==================================================")
        choice = input("Chọn chức năng (1-6): ").strip()
        if choice == "1":
            display_market(players)
        elif choice == "2":
            invest_tokens(players)
        elif choice == "3":
            withdraw_tokens(players)
        elif choice == "4":
            update_form(players)
        elif choice == "5":
            calculate_match_points(players)
        elif choice == "6":
            print("Đóng hệ thống Rikkei Esports Fantasy.")
            logging.info("System exited successfully.")
            break
        else:
            print("Lựa chọn không hợp lệ.")
            logging.warning("Invalid menu choice selected.")
if __name__ == "__main__":
    main()
