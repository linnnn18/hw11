# HW11 第二題：再行銷邀請名單
# 姓名：林羽恩
# 學號：D1320160

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id, "末三碼：", tail, "S：", S)

BUDGET = 100 + S
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                  "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET+1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET-BUDGET//2,   "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                  "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                  "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                  "unsubscribed": False},
]

# 測試一
MAX_SENDS = 3
print("\n學號", student_id, "測試一", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
total_spent = 0
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    checked += 1
    if person["id"] in sent_ids:
        status = "重複"
        print(person["id"], "狀態 =", status, "剩餘預算 =", remaining, "成功人數 =", len(sent_ids))
        i += 1
        continue
    elif person["unsubscribed"] == True:
        status = "已退訂"
        print(person["id"], "狀態 =", status, "剩餘預算 =", remaining, "成功人數 =", len(sent_ids))
        i += 1
        continue
    elif person["cost"] > remaining:
        status = "預算不足"
        print(person["id"], "狀態 =", status, "剩餘預算 =", remaining, "成功人數 =", len(sent_ids))
        i += 1
        continue
    else:
        status = "已發送"
        remaining -= person["cost"]
        total_spent += person["cost"]
        sent_ids.append(person["id"])

    print(person["id"], "狀態 =", status, "剩餘預算 =", remaining, "成功人數 =", len(sent_ids))
    i += 1

print("成功 ID 清單：", sent_ids)
print("總花費：", total_spent)
print("剩餘預算：", remaining)
print("實際檢查筆數：", checked)
print("未檢查筆數：", len(candidates) - checked)

# 測試二：只調整成功發送人數上限；所有狀態重新初始化
MAX_SENDS = 4
print("\n學號", student_id, "測試二", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
total_spent = 0
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    checked += 1
    if person["id"] in sent_ids:
        status = "重複"
        print(person["id"], "狀態 =", status, "剩餘預算 =", remaining, "成功人數 =", len(sent_ids))
        i += 1
        continue
    elif person["unsubscribed"] == True:
        status = "已退訂"
        print(person["id"], "狀態 =", status, "剩餘預算 =", remaining, "成功人數 =", len(sent_ids))
        i += 1
        continue
    elif person["cost"] > remaining:
        status = "預算不足"
        print(person["id"], "狀態 =", status, "剩餘預算 =", remaining, "成功人數 =", len(sent_ids))
        i += 1
        continue
    else:
        status = "已發送"
        remaining -= person["cost"]
        total_spent += person["cost"]
        sent_ids.append(person["id"])

    print(person["id"], "狀態 =", status, "剩餘預算 =", remaining, "成功人數 =", len(sent_ids))
    i += 1

print("成功 ID 清單：", sent_ids)
print("總花費：", total_spent)
print("剩餘預算：", remaining)
print("實際檢查筆數：", checked)
print("未檢查筆數：", len(candidates) - checked)
