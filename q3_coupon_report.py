# HW11 第三題：折扣碼轉換報表
# 姓名：林羽恩
# 學號：D1320160

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id, "末三碼：", tail, "S：", S)

records = [
    {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
    {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,    "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,    "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)},
]

# 測試一：每次統計都從零開始
print("\n學號", student_id, "測試一", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    orders = None
    rate = None

    if record["raw_orders"] is None:
        status = "缺漏"
        counts["缺漏"] += 1
    else:
        try:
            orders = int(record["raw_orders"])
        except ValueError:
            status = "格式錯誤"
            counts["格式錯誤"] += 1
        else:
            if orders < 0 or orders > record["visits"]:
                status = "範圍錯誤"
                counts["範圍錯誤"] += 1
            else:
                status = "有效"
                counts["有效"] += 1
                total_visits += record["visits"]
                total_orders += orders
                if record["visits"] > 0:
                    rate = orders / record["visits"]

    if status == "有效":
        print(record["id"], "狀態 =", status, "兌換次數 =", orders, "單筆轉換率 =", rate)
    else:
        print(record["id"], "狀態 =", status)

if total_visits == 0:
    overall_rate = None
else:
    overall_rate = total_orders / total_visits

print("分類筆數：", counts)
print("有效總到站人次：", total_visits)
print("有效總兌換次數：", total_orders)
print("有效資料加總轉換率：", overall_rate)

# 測試二：來源資料更正 R6 visits，統計重新初始化
records[5]["visits"] = 3
print("\n學號", student_id, "測試二", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    orders = None
    rate = None

    if record["raw_orders"] is None:
        status = "缺漏"
        counts["缺漏"] += 1
    else:
        try:
            orders = int(record["raw_orders"])
        except ValueError:
            status = "格式錯誤"
            counts["格式錯誤"] += 1
        else:
            if orders < 0 or orders > record["visits"]:
                status = "範圍錯誤"
                counts["範圍錯誤"] += 1
            else:
                status = "有效"
                counts["有效"] += 1
                total_visits += record["visits"]
                total_orders += orders
                if record["visits"] > 0:
                    rate = orders / record["visits"]

    if status == "有效":
        print(record["id"], "狀態 =", status, "兌換次數 =", orders, "單筆轉換率 =", rate)
    else:
        print(record["id"], "狀態 =", status)

if total_visits == 0:
    overall_rate = None
else:
    overall_rate = total_orders / total_visits

print("分類筆數：", counts)
print("有效總到站人次：", total_visits)
print("有效總兌換次數：", total_orders)
print("有效資料加總轉換率：", overall_rate)
