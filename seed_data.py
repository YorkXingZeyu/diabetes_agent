"""
seed_data.py — 生成一个月的模拟糖尿病患者数据
数据范围：2026-02-01 至 2026-02-28（共28天）

运行方式：python seed_data.py
注意：会追加写入数据库，不会清空已有数据；
     如需全新写入，请先在「数据管理」页清空对应表。
"""

import sys
import random
from pathlib import Path
from datetime import datetime, timedelta

# Windows 终端强制 UTF-8 输出
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

sys.path.insert(0, str(Path(__file__).parent))
import db

random.seed(42)

# ── 日期范围 ─────────────────────────────────────────────────────────────────
START = datetime(2026, 2, 1)
DAYS  = 28   # 2月共28天


def ts(day_offset: int, hour: int, minute: int = 0) -> str:
    """返回格式化时间戳字符串"""
    dt = START + timedelta(days=day_offset, hours=hour, minutes=minute)
    return dt.strftime("%Y-%m-%d %H:%M:%S")


# ── 初始化数据库 ──────────────────────────────────────────────────────────────
db.init_db()
print("=" * 50)
print("  糖小智 · 模拟数据生成")
print("  患者：张建国，男，62岁，2型糖尿病")
print("  时间：2026-02-01 至 2026-02-28")
print("=" * 50)


# ════════════════════════════════════════════════
# 1. 血糖数据
# ════════════════════════════════════════════════
# 背景：2月上旬春节期间（d=0~6）饮食放松，血糖偏高；
#       中旬恢复控制，血糖明显改善；下旬趋于稳定。

count = 0
for d in range(DAYS):

    # 阶段偏差
    if d <= 6:      # 春节期间
        f_bias, pm_bias = 1.4, 2.2
    elif d <= 13:   # 节后调整
        f_bias, pm_bias = 0.6, 1.0
    else:           # 恢复稳定
        f_bias, pm_bias = 0.0, 0.2

    # ── 空腹血糖（每天07:00-07:20）──────────────────
    fv = round(6.4 + f_bias + random.uniform(-0.4, 0.7), 1)
    fv = max(4.5, min(14.9, fv))
    db.insert_glucose(fv, "fasting",
                      notes="空腹测量",
                      ts=ts(d, 7, random.randint(0, 20)))
    count += 1

    # ── 早餐后2h（09:30-10:00）──────────────────────
    pv = round(8.8 + pm_bias + random.uniform(-0.8, 1.2), 1)
    pv = max(5.0, min(16.7, pv))
    db.insert_glucose(pv, "post_meal",
                      meal_offset_min=120,
                      notes="早餐后2小时",
                      ts=ts(d, 9, random.randint(30, 55)))
    count += 1

    # ── 午餐后2h（14:00-14:30，隔天测）─────────────
    if d % 2 == 0:
        pv2 = round(8.5 + pm_bias + random.uniform(-0.8, 1.0), 1)
        pv2 = max(5.0, min(16.7, pv2))
        db.insert_glucose(pv2, "post_meal",
                          meal_offset_min=120,
                          notes="午餐后2小时",
                          ts=ts(d, 14, random.randint(0, 30)))
        count += 1

    # ── 睡前血糖（21:30-22:00，每3天测一次）────────
    if d % 3 == 0:
        bv = round(7.0 + f_bias * 0.5 + random.uniform(-0.6, 0.9), 1)
        bv = max(4.5, min(13.0, bv))
        db.insert_glucose(bv, "bedtime",
                          notes="睡前检测",
                          ts=ts(d, 21, random.randint(30, 59)))
        count += 1

    # ── 随机血糖（每5天一次，下午）──────────────────
    if d % 5 == 3:
        rv = round(7.8 + pm_bias * 0.4 + random.uniform(-1.2, 1.5), 1)
        rv = max(4.0, min(16.7, rv))
        note = "头晕随测" if rv < 4.5 else "随机检测"
        db.insert_glucose(rv, "random",
                          notes=note,
                          ts=ts(d, 15, random.randint(10, 50)))
        count += 1

print(f"✅ 血糖记录已写入：{count} 条")


# ════════════════════════════════════════════════
# 2. 饮食数据
# ════════════════════════════════════════════════
BREAKFASTS = [
    ("燕麦粥+白煮蛋+牛奶",          35, "low"),
    ("全麦面包+无糖豆浆",            42, "low"),
    ("小米粥+煮鸡蛋+凉拌黄瓜",      38, "low"),
    ("杂粮馒头+豆腐脑",              45, "medium"),
    ("荞麦面条+炒蔬菜",              48, "medium"),
    ("燕麦片+蓝莓+牛奶",            30, "low"),
    ("全麦面包+水煮蛋+黑咖啡",       38, "low"),
]
LUNCHES = [
    ("糙米饭+清炒西兰花+清蒸鱼",    58, "medium"),
    ("杂粮饭+番茄炒蛋+紫菜蛋花汤",  62, "medium"),
    ("荞麦面+牛肉片+蔬菜",          55, "medium"),
    ("米饭+红烧豆腐+炒菠菜",        65, "medium"),
    ("米饭+清蒸虾+炒青菜",          60, "medium"),
    ("杂粮饭+番茄炒西葫芦+炒豆角",  58, "medium"),
    ("米饭+清炒时蔬+鲫鱼汤",        63, "medium"),
    ("米饭+炒木耳+卤鸡腿",          68, "medium"),
]
DINNERS = [
    ("清蒸豆腐+炒油麦菜+小米粥",    42, "low"),
    ("燕麦粥+凉拌黄瓜+白斩鸡",      36, "low"),
    ("蒸红薯+清炒时蔬+鸡蛋汤",      40, "low"),
    ("杂粮饭+清炒芦笋+鲫鱼豆腐汤",  48, "low"),
    ("米饭+番茄炒西葫芦+清蒸虾",    52, "medium"),
    ("荞麦面+牛腩+青菜",             50, "medium"),
    ("米饭+炒木耳+蒸蛋羹",          45, "low"),
    ("小米粥+卤豆腐+炒菠菜",        35, "low"),
]
SNACKS = [
    ("核桃2颗",        6,  "low"),
    ("苹果半个",       15, "low"),
    ("猕猴桃1个",      13, "low"),
    ("无糖酸奶",       10, "low"),
    ("原味坚果一小把",  8,  "low"),
    ("低糖饼干2片",    18, "low"),
]
# 春节高碳水饮食（d=0-6）
FESTIVAL_BREAKFASTS = [
    ("汤圆+甜豆浆",              85, "high"),
    ("年糕+红豆粥",              90, "high"),
    ("糯米饭团+豆浆",            80, "high"),
    ("蛋饺+白粥+咸菜",           55, "medium"),
    ("芝麻汤圆+牛奶",            78, "high"),
    ("糯米藕+豆腐脑",            70, "high"),
    ("年糕炒菜+白粥",            75, "high"),
]
FESTIVAL_LUNCHES = [
    ("白米饭+红烧肉+糖醋排骨+炒年糕",   130, "high"),
    ("白米饭+扣肉+炒时蔬+汤圆",         118, "high"),
    ("白米饭+红烧猪蹄+炒青菜+米饮",     120, "high"),
    ("白米饭+东坡肉+蒸鱼+炒豆腐",       105, "high"),
    ("饺子+汤圆+红烧肉",                 122, "high"),
    ("白米饭+糖醋里脊+炒年糕",          115, "high"),
    ("白米饭+红烧牛腩+炒蔬菜",           98, "high"),
]
FESTIVAL_DINNERS = [
    ("白米饭+红烧鱼+腊肉炒年糕+米酒",   95, "high"),
    ("白米饭+扣肉+炒时蔬",               85, "high"),
    ("水饺+腊肉+炒蔬菜",                 90, "high"),
    ("白米饭+糖醋排骨+腊肠炒饭",         88, "high"),
    ("白米饭+红烧猪蹄+炒青菜",           82, "high"),
    ("饺子+汤圆+炒蔬菜",                  92, "high"),
    ("白米饭+红烧肉+炒年糕",              86, "high"),
]

meal_count = 0
for d in range(DAYS):
    if d <= 6:  # 春节期间
        b = FESTIVAL_BREAKFASTS[d]
        l = FESTIVAL_LUNCHES[d]
        din = FESTIVAL_DINNERS[d]
        notes_b = "春节期间"
        notes_l = "春节聚餐，高碳水高脂"
        notes_d = "春节晚餐"
    else:
        b   = random.choice(BREAKFASTS)
        l   = random.choice(LUNCHES)
        din = random.choice(DINNERS)
        notes_b = notes_l = notes_d = ""

    db.insert_meal(b[0],   b[1],   "breakfast", b[2],   notes=notes_b,
                   ts=ts(d, 7, random.randint(35, 55)))
    db.insert_meal(l[0],   l[1],   "lunch",     l[2],   notes=notes_l,
                   ts=ts(d, 12, random.randint(0, 30)))
    db.insert_meal(din[0], din[1], "dinner",    din[2], notes=notes_d,
                   ts=ts(d, 18, random.randint(0, 30)))
    meal_count += 3

    # 加餐（节期不加，其余约每2天一次，下午15:00-16:00）
    if d > 6 and d % 2 == 1:
        s = random.choice(SNACKS)
        db.insert_meal(s[0], s[1], "snack", s[2],
                       ts=ts(d, 15, random.randint(0, 30)))
        meal_count += 1

print(f"✅ 饮食记录已写入：{meal_count} 条")


# ════════════════════════════════════════════════
# 3. 用药数据
# ════════════════════════════════════════════════
# 方案：格列美脲 2mg（早餐前）+ 二甲双胍 500mg（早晚各一）
# 依从性：春节期间漏了几次晚间二甲双胍；后期基本按时

# 漏服晚间二甲双胍的日期（d=2,4,5,11）
MISSED_EVENING = {2, 4, 5, 11}

med_count = 0
for d in range(DAYS):
    # 早餐服药（格列美脲 + 晨间二甲双胍）
    db.insert_med("格列美脲", "2mg × 1片", 1,
                  notes="早餐前服用",
                  ts=ts(d, 7, random.randint(25, 45)))
    db.insert_med("二甲双胍", "500mg × 1片", 1,
                  notes="早餐随服",
                  ts=ts(d, 7, random.randint(45, 59)))
    med_count += 2

    # 晚间二甲双胍
    taken = 0 if d in MISSED_EVENING else 1
    note  = "春节忙碌，漏服" if not taken else "晚餐随服"
    db.insert_med("二甲双胍", "500mg × 1片", taken,
                  notes=note,
                  ts=ts(d, 18, random.randint(30, 55)))
    med_count += 1

print(f"✅ 用药记录已写入：{med_count} 条  "
      f"（漏服 {len(MISSED_EVENING)} 次，依从性 "
      f"{round((med_count - len(MISSED_EVENING)) / med_count * 100)}%）")


# ════════════════════════════════════════════════
# 4. 运动数据
# ════════════════════════════════════════════════
# 春节前3天（d=0-2）基本不运动；节中适当走动；节后恢复规律锻炼

REST_DAYS = {0, 1, 2, 6, 10, 17, 24}  # 完全休息日

ex_count = 0
for d in range(DAYS):
    if d in REST_DAYS:
        continue

    date    = START + timedelta(days=d)
    weekday = date.weekday()   # 0=周一, 6=周日

    if d <= 6:
        # 春节期间：只有短暂散步
        db.insert_exercise("散步", random.randint(15, 25), "low",
                           notes="春节期间散步消食",
                           ts=ts(d, 17, random.randint(0, 30)))
        ex_count += 1
    elif weekday in (1, 3):    # 周二、四：晨练太极拳
        db.insert_exercise("太极拳", random.randint(25, 35), "low",
                           notes="晨练",
                           ts=ts(d, 6, random.randint(30, 55)))
        ex_count += 1
    elif weekday == 5:         # 周六：骑自行车
        db.insert_exercise("骑自行车", random.randint(40, 50), "moderate",
                           notes="周末骑行",
                           ts=ts(d, 9, random.randint(0, 30)))
        ex_count += 1
    elif weekday == 6:         # 周日：偶尔散步
        if random.random() < 0.5:
            db.insert_exercise("散步", random.randint(20, 30), "low",
                               ts=ts(d, 16, random.randint(0, 30)))
            ex_count += 1
    else:                      # 周一、三、五：傍晚快走
        db.insert_exercise("快走", random.randint(30, 45), "moderate",
                           notes="晚饭后快走",
                           ts=ts(d, 19, random.randint(0, 30)))
        ex_count += 1

print(f"✅ 运动记录已写入：{ex_count} 条")


# ════════════════════════════════════════════════
# 5. 就诊记录
# ════════════════════════════════════════════════
db.insert_visit(
    ts=ts(8, 9, 0),
    hospital="北京协和医院",
    department="内分泌科",
    doctor="李文涛主任医师",
    diagnosis="2型糖尿病。春节期间饮食控制欠佳，空腹血糖升至8.5 mmol/L，"
              "HbA1c 7.8%，较上次随访有所上升。",
    prescription="格列美脲 2mg 每日早餐前1次；二甲双胍 500mg 每日早晚各1次。"
                 "叮嘱节后严格控制饮食，坚持运动，1个月后复查。",
    notes="节后第一次复诊，因春节期间进食较多高碳水、高脂食物，血糖控制变差。"
          "医生建议节后2周内每日检测空腹及餐后血糖，做好饮食日记。"
)

db.insert_visit(
    ts=ts(22, 10, 30),
    hospital="北京协和医院",
    department="内分泌科",
    doctor="李文涛主任医师",
    diagnosis="2型糖尿病。血糖控制明显改善，空腹血糖降至6.8 mmol/L，"
              "HbA1c 7.1%，TIR 约75%。",
    prescription="格列美脲 2mg 每日早餐前1次；二甲双胍 500mg 每日早晚各1次（维持原方案）。"
                 "继续坚持低GI饮食和每日运动，3个月后复查糖化血红蛋白。",
    notes="月底随访，经过2周饮食控制和规律运动，血糖显著改善。"
          "医生对当前进展表示满意，鼓励保持。"
)

print(f"✅ 就诊记录已写入：2 条")


# ════════════════════════════════════════════════
# 汇总
# ════════════════════════════════════════════════
print()
print("=" * 50)
print("  🎉 模拟数据生成完成！")
print()
print("  数据摘要（2026-02-01 至 2026-02-28）：")
print(f"    · 血糖记录：{count} 条")
print(f"    · 饮食记录：{meal_count} 条")
print(f"    · 用药记录：{med_count} 条（{len(MISSED_EVENING)} 次漏服）")
print(f"    · 运动记录：{ex_count} 条")
print(f"    · 就诊记录：2 条")
print()
print("  患者特征：")
print("    · 春节期间（2/1-2/7）饮食放松，血糖明显偏高")
print("    · 节后主动调整饮食+规律运动，血糖逐步改善")
print("    · 漏服 4 次晚间二甲双胍（依从性约95%）")
print("    · 2/9 和 2/23 各就诊一次，月底指标好转")
print("=" * 50)
print()
print("  请重启或刷新糖小智即可看到数据。")
