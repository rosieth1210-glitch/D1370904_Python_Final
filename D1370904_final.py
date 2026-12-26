# 班級：甲三
# 姓名：張庭瑄
# 學號：D1370904
# Python 期末考上機實作：廣告成效分析與投放建議

ads = [
    {"campaign": " A_Search ", "impressions": 1000, "clicks": 30, "cost": 600, "orders": 6},
    {"campaign": "B_Social", "impressions": 2000, "clicks": 40, "cost": 600, "orders": 3},
    {"campaign": "C_Video", "impressions": 0, "clicks": 0, "cost": 0, "orders": 0},
    {"campaign": "D_Email", "impressions": 500, "clicks": 20, "cost": 200, "orders": 0},
    {"campaign": "E_Retarget", "impressions": 1000, "clicks": 40, "cost": 900, "orders": 6},
    {"campaign": "F_Event", "impressions": 1000, "clicks": 0, "cost": 0, "orders": 0}
]

CTR_MIN = 0.03
CPA_LIMIT = 100


def calc_metrics(impressions, clicks, cost, orders):
    if impressions == 0:
        ctr = None
    else:
        ctr = clicks / impressions

    if orders == 0:
        cpa = None
    else:
        cpa = cost / orders

    return ctr, cpa


def decide(impressions, ctr, cpa, ctr_min=0.03, cpa_limit=100):
    if impressions == 0:
        return "尚無曝光"
    elif ctr >= ctr_min and cpa is not None and cpa <= cpa_limit:
        return "加碼"
    elif ctr >= ctr_min:
        return "觀察轉換"
    else:
        return "換素材"


def analyze_ads(test_name, data, ctr_min, cpa_limit):
    # 每組測試都重新初始化統計資料
    scale_list = []
    counts = {
        "尚無曝光": 0,
        "加碼": 0,
        "觀察轉換": 0,
        "換素材": 0
    }

    total_impressions = 0
    total_clicks = 0
    total_cost = 0
    total_orders = 0

    print("\n==========", test_name, "==========")
    print("CTR_MIN =", ctr_min, "CPA_LIMIT =", cpa_limit)

    for ad in data:
        # 清理名稱，但不修改 ads 原始資料
        clean_name = ad["campaign"].strip().lower()

        impressions = ad["impressions"]
        clicks = ad["clicks"]
        cost = ad["cost"]
        orders = ad["orders"]

        ctr, cpa = calc_metrics(impressions, clicks, cost, orders)
        suggestion = decide(impressions, ctr, cpa, ctr_min, cpa_limit)

        counts[suggestion] += 1

        if suggestion == "加碼":
            scale_list.append(clean_name)

        total_impressions += impressions
        total_clicks += clicks
        total_cost += cost
        total_orders += orders

        ctr_text = "NA" if ctr is None else f"{ctr:.2%}"
        cpa_text = "NA" if cpa is None else f"{cpa:.2f}"

        print(
            f"{clean_name}  CTR={ctr_text}  "
            f"CPA={cpa_text}  建議={suggestion}"
        )

    # 以總和計算整體指標，不平均各支廣告指標
    if total_impressions == 0:
        overall_ctr = None
    else:
        overall_ctr = total_clicks / total_impressions

    if total_orders == 0:
        overall_cpa = None
    else:
        overall_cpa = total_cost / total_orders

    overall_ctr_text = "NA" if overall_ctr is None else f"{overall_ctr:.2%}"
    overall_cpa_text = "NA" if overall_cpa is None else f"{overall_cpa:.2f}"

    print("--- 整體摘要 ---")
    print("廣告數：", len(data))
    print("分類筆數：", counts)
    print("加碼名單：", scale_list)
    print("總曝光：", total_impressions)
    print("總點擊：", total_clicks)
    print("總花費：", total_cost)
    print("總訂單：", total_orders)
    print("整體 CTR：", overall_ctr_text)
    print("整體 CPA：", overall_cpa_text)


# 測試一：完整資料，CTR_MIN=0.03，CPA_LIMIT=100
analyze_ads("測試一", ads, 0.03, 100)

# 測試二：完整資料，只將 CTR_MIN 改為 0.04
analyze_ads("測試二", ads, 0.04, 100)

# 測試三：只有零曝光的廣告
analyze_ads("測試三", [ads[2]], 0.03, 100)

# 測試四：空資料
analyze_ads("測試四", [], 0.03, 100)

# 短說明：
# (1) 零訂單時 CPA 的分母為 0，無法進行 cost / orders 計算，
#     因此以 None 表示無法計算，而不是將 CPA 當成 0。
# (2) 測試二只有 a_search 的建議改變：由「加碼」改為「換素材」。
#     因為其 CTR 為 3%，低於測試二的 4% 門檻；其他廣告建議不變。
