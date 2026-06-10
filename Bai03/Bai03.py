import logging
matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]
LINE = "="*60
LINETHIN = "-"*60
# logging.basicConfig(
#     level=logging.DEBUG,
#     format= '%(asctime)s - %(levelname)s - %(message)s',
#     handlers=[logging.StreamHandler()]
# )
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

logger = logging.getLogger("He_Thong_Quan_Ly_Giai_Dau")
logger.setLevel(level=logging.DEBUG)

# console_handler = logging.StreamHandler()
# console_handler.setLevel(logging.INFO)
# console_handler.setFormatter(formatter)

file_handler = logging.FileHandler('tournament_app.log', encoding="utf-8")
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(formatter)

# logger.addHandler(console_handler)
logger.addHandler(file_handler)


def check_the_list_is_empty(match_list) -> bool:
    if(len(match_list) == 0):
        return True
    return False 
def check_id_is_in_the_list(match_list, id_to_find) -> bool:
    return any(item["match_id"] == id_to_find for item in match_list)
def find_match_by_id(match_list, id_to_find) -> int:
    return next((i for i, value in enumerate(match_list) if (value["match_id"] == id_to_find)), -1)
def check_number(num) -> int | None:
    try:
        num = int(num)
        if(num < 0):
            print("Điểm số phải lớn hơn hoặc bằng 0")
            logger.error("Negative score input detected: -1")
            return None 
    except Exception:
        print("Điểm số phải là số nguyên vui lòng nhập lại")
        logger.error(f"Invalid score input. Error: invalid literal for int() with base 10: '{num}'")
        return None
    else:
        return num
def determine_winner(match) -> str:
    if match["status"] == "Pending":
        return f"{match['match_id']}: Trận đấu chưa diễn ra"
    
    if match["score_a"] == match["score_b"]:
        return f"{match['match_id']}: {match['team_a']} {match['score_a']}-{match['score_b']} {match['team_b']} | Kết quả: Hòa"
        
    winning_team = match["team_a"] if (match["score_a"] > match["score_b"]) else match["team_b"]
    return f"{match['match_id']}: {match['team_a']} {match['score_a']}-{match['score_b']} {match['team_b']} | Kết quả: {winning_team}"
    
def display_matches(match_list):
    """ 
        HÀM NÀY ĐỂ HIỆN DANH SÁCH ĐỘI !
    """
    if(check_the_list_is_empty(match_list)):
        logger.warning("Hiện chưa có trận đấu nào trong hệ thống.")
        return 
    print("LỊCH THI ĐÁU & KẾT QUẢ".center(71, "="))
    print(f'| {"MÃ TRẬN":<10} | {"ĐỘI A":<10} | {"ĐỘI B":<10} | {"TỶ SỐ":<10} | {"TRẠNG THÁI":<15} |')
    print("-"*71)
    for team in match_list:
        score_str = f"{team.get("score_a", "???")} - {team.get("score_b", "???")}"
        print(f'| {team.get("match_id", "???"):<10} | '
              f'{team.get("team_a", "???"):<10} | '
              f'{team.get("team_b", "???"):<10} | '
              f'{score_str:<10} | '
              f'{team.get("status", "???"):<15} |')
    print("="*71)
    logger.info("User viewed the match list")

def add_new_match(match_list):
    """ 
        HÀM NÀY ĐỂ THÊM 1 TRẬN ĐẤU MỚI VÀO LIST
    """
    print("-"*90)
    print(" THÊM TRẬN ĐẤU MỚI ".center(90, "="))
    while True:
        id_match_to_add = input("Nhập mã trận đấu: ").strip().upper()
        if (not id_match_to_add):
            print("Mã trận đáu không được để trống !")
            logger.warning("User tried to add a match with empty match ID")
            continue 
        if(check_id_is_in_the_list(match_list, id_match_to_add)):
            print(f"Lỗi: Mã trận đấy {id_match_to_add} đã tồn tại")
            logger.warning(f"Match ID {id_match_to_add} already exists")
            continue 
        break 
    while True:
        team_a = input("Nhập tên đội A: ").strip().upper()
        if(not team_a):
            print("Tên đội không được để trống ! Vui lòng nhập lại")
            logger.warning("User tried to add a match with empty team name")
            continue 
        break 
    while True:
        team_b = input("Nhập tên đội B: ").strip().upper()
        if(not team_b):
            print("Tên đội không được để trống ! Vui lòng nhập lại")
            logger.warning("User tried to add a match with empty team name")
            continue 
        break 
    match_list.append(
        {
            "match_id": id_match_to_add,
            "team_a": team_a,
            "team_b": team_b,
            "score_a": 0,
            "score_b": 0,
            "status": "Pending"
        }
    )
    logger.info(f"Match {id_match_to_add} added successfully")
    

def  update_score(match_list):
    """ 
        HÀM NÀY ĐỂ CẬP NHẬT TỶ SỐ TRẬN ĐẤU
    """    
    print("-"*90)
    print(" CẬP NHẬT TỶ SỐ TRẬN ĐẤU ".center(90, "="))
    while True:
        id_match_to_update = input("Nhập mã trận đấu cần cập nhật: ").strip().upper()
        if (not id_match_to_update):
            print("Mã trận đáu không được để trống !")
            logger.warning("User tried to add a match with empty match ID")
            continue 
        if(not check_id_is_in_the_list(match_list, id_match_to_update)):
            print(f"Lỗi: Không tìm thấy trận đấu mang mã {id_match_to_update}.")
            logger.warning(f"User tried to update non-existing match {id_match_to_update}")
            continue 
        break 
    find_index = find_match_by_id(match_list,  id_match_to_update)
    print(f"Trận đấu: {match_list[find_index]["team_a"]} và {match_list[find_index]["team_b"]} ({match_list[find_index]["status"]})")
    while True:
        new_score_a = check_number(input("Nhập điểm đội A: "))
        if new_score_a is None:
            continue 
        break
    while True:
        new_score_b = check_number(input("Nhập điểm đội B: "))
        if new_score_b is None:
            continue 
        break
    
    while True:
        yes_or_no = input(f'Tỷ số đang là {new_score_a}-{new_score_b}. Trọng tài có xác nhận đã hoàn thành hay không ? (y/n): ').strip().lower()
        if(not yes_or_no):
            print("Không được nhập trống !")
            continue 
        if(yes_or_no not in ["y", "n"]):
            print("Phải nhập y - yes hoặc n - no !")
            continue 
        break
    if(yes_or_no == "y"):
        
        match_list[find_index].update(
            {
                "score_a": new_score_a,
                "score_b": new_score_b,
                "status": "Completed"
            }
        )
    else:
        match_list[find_index].update(
            {
                "score_a": new_score_a,
                "score_b": new_score_b
            }
        )
    print(f"Thành công: Đã cập nhật tỷ số cho trận đấu {id_match_to_update}")
    logger.info(f"Match {id_match_to_update} score updated successfully")
    
def generate_report(match_list):
    """ 
        HÀM THỐNG KÊ :Đ
    """
    dict_comple = {"win": 0, "draw": 0, "not started":0}
    if(check_the_list_is_empty(match_list)):
        print("Mảng các đội rỗng !")
        return 
    print("-"*60)
    print(" BÁO CÁO THỐNG KÊ GIẢI ĐẤU ".center(60, "="))
    for item in match_list:
        if(item["status"] == "Pending"):
            dict_comple["not started"] += 1
            continue 
        if(item["score_a"] == item["score_b"]):
            dict_comple["draw"] += 1
            continue
        if (item["score_a"] != item["score_b"] and item["status"] == "Completed"):
            dict_comple["win"] += 1
            print(determine_winner(item))
    if(dict_comple["win"] == 0):
        print("Chưa có trận đấu nào hoàn thành.")
    print(f"Tổng số trận đã hoàn thành: {dict_comple["win"]}")
    logger.info("User generated tournament report.")
    
def show_menu() -> int:
    """  
        HÀM NÀY CHỈ HIỆN MENU ;-; 
    """
    return int(input(
        f'{LINETHIN}\n'
        f'{" HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS ".center(60, "=")}\n'
        f'{"[1]. Hiển thị lịch thi đáy & kết quả".ljust(60, " ")}\n'
        f'{"[2]. Thêm trận đấu mới".ljust(60, " ")}\n'
        f'{"[3]. Cập nhật tỷ số trận đấu".ljust(60, " ")}\n'
        f'{"[4]. Báo cáo thống kê".ljust(60, " ")}\n'
        f'{"[5]. Thoát chương trình".ljust(60, " ")}\n'
        f'{LINE}\n'
        f'>>> Lựa chọn của bạn: '
    ))
    
    
def main():
    while True: 
        try:
            choose = show_menu()
        except ValueError:
            logger.error("DỮ LIỆU PHẢI LÀ SỐ !")
            continue
        match choose:
            case 1:
                print()
                display_matches(matches)
                print()
            case 2:
                print()
                add_new_match(matches)
                print()
            case 3:
                print()
                update_score(matches)
                print()
            case 4:
                print()
                generate_report(matches)
                print()
            case 5:
                print()
                print("Cảm ơn vì đã sử dụng chương trình !")
                print()
                logger.info("User Escape Succesful ;-;")
                break 
            case _:
                print("Lựa chọn phải từ [1 - 5] !")

if __name__ == "__main__":
    main()
    
    