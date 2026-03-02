"""
tools.py — 9个工具的定义（JSON Schema）+ 实现 + 分发器
"""

import json
import math
import os
from datetime import datetime, timedelta
from pathlib import Path

import db

# ── 风险阈值（ADA / 中国指南）────────────────────────────────────────────────
THRESHOLDS = {
    "CRITICAL_LOW":   3.0,   # 严重低血糖
    "LOW":            3.9,   # 低血糖
    "HIGH_WARNING":  10.0,   # 偏高
    "HIGH_ALERT":    16.7,   # 严重高血糖
    "KETOSIS_RISK":  13.9,   # 连续3次触发酮症提示
}

REPORTS_DIR = Path.home() / ".diabetes_agent" / "reports"
REPORTS_DIR.mkdir(parents=True, exist_ok=True)


# ═══════════════════════════════════════════════════════════════════════════════
# 工具 JSON Schema 定义
# ═══════════════════════════════════════════════════════════════════════════════

TOOLS = [
    {
        "name": "record_glucose",
        "description": (
            "记录一次血糖测量值（mmol/L）。会自动进行风险评估，"
            "返回风险等级和即时建议。用户提到血糖数值时必须调用此工具。"
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "value": {
                    "type": "number",
                    "description": "血糖值，单位 mmol/L"
                },
                "type": {
                    "type": "string",
                    "enum": ["fasting", "pre_meal", "post_meal", "bedtime", "random"],
                    "description": "测量类型：空腹/餐前/餐后/睡前/随机"
                },
                "meal_offset_min": {
                    "type": "integer",
                    "description": "距用餐的分钟数（餐前为负数表示提前量，餐后为正数；其他类型不填）",
                    "default": None
                },
                "notes": {
                    "type": "string",
                    "description": "备注（可选）",
                    "default": ""
                },
                "ts": {
                    "type": "string",
                    "description": "测量时间，格式 'YYYY-MM-DD HH:MM:SS'，不填则使用当前时间"
                }
            },
            "required": ["value", "type"]
        }
    },
    {
        "name": "analyze_glucose",
        "description": (
            "分析指定时间段内的血糖数据，计算均值、标准差、变异系数(CV)、"
            "目标范围内时间(TIR)、低血糖时间(TBR)、高血糖时间(TAR)，"
            "按测量类型分组统计，并生成ASCII趋势图。"
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "days": {
                    "type": "integer",
                    "description": "分析最近几天的数据，默认7天",
                    "default": 7
                }
            },
            "required": []
        }
    },
    {
        "name": "record_meal",
        "description": (
            "记录一次饮食，计算血糖负荷(GL)，预测餐后血糖升幅，"
            "给出饮食建议。"
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "food": {
                    "type": "string",
                    "description": "食物名称/描述"
                },
                "carbs_g": {
                    "type": "number",
                    "description": "碳水化合物克数（估算即可）"
                },
                "meal_type": {
                    "type": "string",
                    "enum": ["breakfast", "lunch", "dinner", "snack"],
                    "description": "餐次类型"
                },
                "gi": {
                    "type": "string",
                    "enum": ["low", "medium", "high"],
                    "description": "血糖生成指数：低(<55)/中(55-70)/高(>70)",
                    "default": "medium"
                },
                "notes": {
                    "type": "string",
                    "description": "备注",
                    "default": ""
                },
                "ts": {
                    "type": "string",
                    "description": "进餐时间，格式 'YYYY-MM-DD HH:MM:SS'，不填则使用当前时间"
                }
            },
            "required": ["food", "carbs_g", "meal_type"]
        }
    },
    {
        "name": "record_medication",
        "description": (
            "记录用药情况。若标记为未服用(taken=false)，自动发出漏服警告。"
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "药物名称"
                },
                "dose": {
                    "type": "string",
                    "description": "剂量描述（如：500mg×2片）",
                    "default": ""
                },
                "taken": {
                    "type": "boolean",
                    "description": "是否已服用，默认true",
                    "default": True
                },
                "notes": {
                    "type": "string",
                    "description": "备注",
                    "default": ""
                },
                "ts": {
                    "type": "string",
                    "description": "服药时间，格式 'YYYY-MM-DD HH:MM:SS'，不填则使用当前时间"
                }
            },
            "required": ["name"]
        }
    },
    {
        "name": "record_exercise",
        "description": (
            "记录运动情况，评估运动后低血糖风险，给出运动建议。"
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "type": {
                    "type": "string",
                    "description": "运动类型（如：散步、跑步、游泳、骑行）"
                },
                "duration_min": {
                    "type": "integer",
                    "description": "运动时长（分钟）"
                },
                "intensity": {
                    "type": "string",
                    "enum": ["low", "moderate", "high"],
                    "description": "运动强度：低/中/高",
                    "default": "moderate"
                },
                "notes": {
                    "type": "string",
                    "description": "备注",
                    "default": ""
                },
                "ts": {
                    "type": "string",
                    "description": "运动时间，格式 'YYYY-MM-DD HH:MM:SS'，不填则使用当前时间"
                }
            },
            "required": ["type", "duration_min"]
        }
    },
    {
        "name": "assess_risk",
        "description": (
            "评估近24小时内所有血糖读数的风险状态。"
            "检测低血糖、高血糖事件，若连续3次>13.9 mmol/L则触发酮症风险提示。"
            "用户描述症状（头晕、出汗、心悸等）时必须调用此工具。"
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "hours": {
                    "type": "integer",
                    "description": "检查最近几小时的数据，默认24小时",
                    "default": 24
                }
            },
            "required": []
        }
    },
    {
        "name": "analyze_patterns",
        "description": (
            "深度分析血糖行为模式：识别黎明现象、餐后峰值、"
            "运动应激反应、漏服药物相关性，生成因果假设和个性化建议。"
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "days": {
                    "type": "integer",
                    "description": "分析最近几天，默认14天",
                    "default": 14
                }
            },
            "required": []
        }
    },
    {
        "name": "generate_report",
        "description": (
            "生成健康报告，包含TIR条形图、用药依从性、饮食碳水趋势等，"
            "同时输出TXT和HTML两种格式。"
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "days": {
                    "type": "integer",
                    "description": "报告涵盖最近几天，默认7天",
                    "default": 7
                },
                "report_name": {
                    "type": "string",
                    "description": "报告文件名前缀（可选）",
                    "default": ""
                }
            },
            "required": []
        }
    },
    {
        "name": "get_emergency_protocol",
        "description": (
            "获取紧急情况处理流程。支持4种场景："
            "轻度低血糖/严重低血糖/高血糖/DKA（糖尿病酮症酸中毒）。"
            "用户描述紧急症状时立即调用。"
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "situation": {
                    "type": "string",
                    "enum": ["mild_hypo", "severe_hypo", "hyperglycemia", "dka"],
                    "description": (
                        "情景类型："
                        "mild_hypo=轻度低血糖(3.0-3.9), "
                        "severe_hypo=严重低血糖(<3.0), "
                        "hyperglycemia=高血糖(>16.7), "
                        "dka=酮症酸中毒"
                    )
                }
            },
            "required": ["situation"]
        }
    },
]


# ═══════════════════════════════════════════════════════════════════════════════
# 辅助函数
# ═══════════════════════════════════════════════════════════════════════════════

def _classify_glucose(value: float) -> tuple[str, str]:
    """返回 (风险等级, 描述)"""
    if value < THRESHOLDS["CRITICAL_LOW"]:
        return "CRITICAL", f"⚠️ 严重低血糖！{value:.1f} mmol/L（< 3.0）"
    elif value < THRESHOLDS["LOW"]:
        return "WARNING", f"⚠️ 低血糖！{value:.1f} mmol/L（3.0–3.9）"
    elif value <= THRESHOLDS["HIGH_WARNING"]:
        return "NORMAL", f"✅ 目标范围内 {value:.1f} mmol/L（3.9–10.0）"
    elif value <= THRESHOLDS["HIGH_ALERT"]:
        return "HIGH_WARNING", f"📈 血糖偏高 {value:.1f} mmol/L（10.0–16.7）"
    else:
        return "HIGH_ALERT", f"🚨 严重高血糖！{value:.1f} mmol/L（> 16.7）"


def _ascii_trend(values: list[float], width: int = 40) -> str:
    """生成简单 ASCII 趋势图"""
    if not values:
        return "（暂无数据）"
    min_v, max_v = min(values), max(values)
    rng = max_v - min_v if max_v != min_v else 1.0
    bars = []
    for v in values[-width:]:
        filled = int((v - min_v) / rng * 8)
        bar = "▁▂▃▄▅▆▇█"[min(filled, 7)]
        bars.append(bar)
    return (
        f"{''.join(bars)}\n"
        f"  低:{min_v:.1f}  高:{max_v:.1f}  最新:{values[-1]:.1f} mmol/L"
    )


def _safe_std(values: list[float]) -> float:
    if len(values) < 2:
        return 0.0
    mean = sum(values) / len(values)
    variance = sum((x - mean) ** 2 for x in values) / (len(values) - 1)
    return math.sqrt(variance)


# ═══════════════════════════════════════════════════════════════════════════════
# 工具实现
# ═══════════════════════════════════════════════════════════════════════════════

def tool_record_glucose(value: float, type: str, notes: str = "",
                        meal_offset_min: int = None, ts: str = None) -> dict:
    rid = db.insert_glucose(value, type, notes, meal_offset_min, ts)
    level, desc = _classify_glucose(value)

    type_labels = {
        "fasting":   "空腹",
        "pre_meal":  "餐前",
        "post_meal": "餐后",
        "bedtime":   "睡前",
        "random":    "随机",
    }

    result = {
        "id": rid,
        "value": value,
        "type": type_labels.get(type, type),
        "risk_level": level,
        "risk_description": desc,
        "recorded_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }

    # 即时建议
    if level == "CRITICAL":
        result["immediate_action"] = (
            "立即补充15g快速碳水（如：3片葡萄糖片 / 半杯果汁 / 1大勺蜂蜜），"
            "15分钟后复测，若仍<3.9则重复。如意识不清立即拨打120！"
        )
    elif level == "WARNING":
        result["immediate_action"] = (
            "补充15g碳水（饼干、糖果等），15分钟后复测血糖。"
            "告知身边人，暂勿独自驾车或运动。"
        )
    elif level == "HIGH_ALERT":
        result["immediate_action"] = (
            "多喝水，检查是否有酮症症状（恶心、腹痛、呼吸有果味）。"
            "若有症状或血糖>20 mmol/L，请立即就医。"
        )

    # 酮症风险检测（连续最近3次是否>13.9）
    recent = db.get_glucose_last_n(3)
    if len(recent) >= 3 and all(r["value"] > THRESHOLDS["KETOSIS_RISK"] for r in recent):
        result["ketosis_warning"] = (
            "连续3次血糖均>13.9 mmol/L，存在酮症酸中毒风险！"
            "请立即检测尿酮或血酮，如阳性请急诊就医。"
        )

    return result


def tool_analyze_glucose(days: int = 7) -> dict:
    hours = days * 24
    records = db.get_glucose(hours)

    if not records:
        return {"message": f"最近{days}天暂无血糖记录，请先记录血糖数据。"}

    values = [r["value"] for r in records]
    mean_v = sum(values) / len(values)
    std_v = _safe_std(values)
    cv = (std_v / mean_v * 100) if mean_v > 0 else 0

    # TIR / TBR / TAR
    tir = sum(1 for v in values if THRESHOLDS["LOW"] <= v <= THRESHOLDS["HIGH_WARNING"])
    tbr = sum(1 for v in values if v < THRESHOLDS["LOW"])
    tar = sum(1 for v in values if v > THRESHOLDS["HIGH_WARNING"])
    total = len(values)

    # 按类型分组
    by_type: dict[str, list[float]] = {}
    for r in records:
        by_type.setdefault(r["type"], []).append(r["value"])

    type_stats = {}
    type_labels = {
        "fasting":   "空腹",
        "pre_meal":  "餐前",
        "post_meal": "餐后",
        "bedtime":   "睡前",
        "random":    "随机",
    }
    for t, vs in by_type.items():
        type_stats[type_labels.get(t, t)] = {
            "count": len(vs),
            "mean": round(sum(vs) / len(vs), 2),
            "min": round(min(vs), 2),
            "max": round(max(vs), 2),
        }

    return {
        "period_days": days,
        "total_readings": total,
        "mean": round(mean_v, 2),
        "std": round(std_v, 2),
        "cv_percent": round(cv, 1),
        "tir_percent": round(tir / total * 100, 1),
        "tbr_percent": round(tbr / total * 100, 1),
        "tar_percent": round(tar / total * 100, 1),
        "by_type": type_stats,
        "trend_chart": _ascii_trend(values),
        "assessment": (
            "血糖控制良好 ✅" if tir / total >= 0.7
            else "血糖控制一般，建议咨询医生 ⚠️" if tir / total >= 0.5
            else "血糖控制欠佳，请尽快就医 🚨"
        )
    }


def tool_record_meal(food: str, carbs_g: float, meal_type: str,
                     gi: str = "medium", notes: str = "", ts: str = None) -> dict:
    rid = db.insert_meal(food, carbs_g, meal_type, gi, notes, ts)

    # 血糖负荷 GL = (GI × carbs_g) / 100
    gi_values = {"low": 40, "medium": 62, "high": 85}
    gi_num = gi_values.get(gi, 62)
    gl = round(gi_num * carbs_g / 100, 1)

    # 预测餐后升幅（简化模型）
    predicted_rise = round(carbs_g * 0.08 * (gi_num / 55), 2)

    meal_labels = {
        "breakfast": "早餐", "lunch": "午餐",
        "dinner": "晚餐", "snack": "加餐"
    }
    gi_labels = {"low": "低GI（<55）", "medium": "中GI（55-70）", "high": "高GI（>70）"}

    advice = []
    if gl > 20:
        advice.append("血糖负荷较高，建议搭配蔬菜和蛋白质，餐后适当步行15分钟。")
    if gi == "high":
        advice.append("高GI食物会引起血糖快速上升，建议下次选择低GI替代品。")
    if carbs_g > 60:
        advice.append(f"本餐碳水摄入{carbs_g}g，偏多，餐后2小时请记录血糖。")
    if not advice:
        advice.append("饮食记录已保存，请在餐后2小时测量血糖以了解您的个人反应。")

    return {
        "id": rid,
        "food": food,
        "meal_type": meal_labels.get(meal_type, meal_type),
        "carbs_g": carbs_g,
        "gi_level": gi_labels.get(gi, gi),
        "glycemic_load": gl,
        "predicted_rise_mmol": predicted_rise,
        "advice": advice,
    }


def tool_record_medication(name: str, dose: str = "",
                           taken: bool = True, notes: str = "",
                           ts: str = None) -> dict:
    rid = db.insert_med(name, dose, int(taken), notes, ts)

    result = {
        "id": rid,
        "medication": name,
        "dose": dose or "未指定",
        "taken": taken,
        "recorded_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }

    if not taken:
        result["warning"] = (
            f"⚠️ 漏服警告：{name} 未服用！"
            "漏服降糖药可能导致血糖升高。请咨询医生是否需要补服，"
            "切勿自行加倍剂量。"
        )
    else:
        result["message"] = f"✅ {name} 用药记录已保存。"

    return result


def tool_record_exercise(type: str, duration_min: int,
                         intensity: str = "moderate", notes: str = "",
                         ts: str = None) -> dict:
    rid = db.insert_exercise(type, duration_min, intensity, notes, ts)

    intensity_labels = {"low": "低强度", "moderate": "中等强度", "high": "高强度"}
    risk_info = {}

    # 运动后低血糖风险评估
    if intensity == "high" and duration_min >= 45:
        risk_info["hypo_risk"] = "HIGH"
        risk_info["advice"] = (
            "高强度运动>45分钟后，未来4-8小时内低血糖风险较高。"
            "建议：运动后30分钟测血糖；睡前血糖<7.0时加餐；"
            "夜间设置提醒，防止夜间低血糖。"
        )
    elif intensity == "moderate" and duration_min >= 30:
        risk_info["hypo_risk"] = "MODERATE"
        risk_info["advice"] = (
            "中等强度运动后血糖可能下降。建议运动后1小时内测血糖，"
            "如<5.5 mmol/L 请适量加餐（15g碳水）。"
        )
    else:
        risk_info["hypo_risk"] = "LOW"
        risk_info["advice"] = "运动强度较低，低血糖风险不高，继续保持活跃状态！"

    return {
        "id": rid,
        "exercise_type": type,
        "duration_min": duration_min,
        "intensity": intensity_labels.get(intensity, intensity),
        **risk_info,
        "calories_est": round(duration_min * {"low": 3, "moderate": 5, "high": 8}.get(intensity, 5), 0),
    }


def tool_assess_risk(hours: int = 24) -> dict:
    records = db.get_glucose(hours)

    if not records:
        return {
            "status": "NO_DATA",
            "message": f"最近{hours}小时内暂无血糖记录。",
            "alerts": []
        }

    values = [r["value"] for r in records]
    alerts = []

    # 低血糖事件
    critical_events = [v for v in values if v < THRESHOLDS["CRITICAL_LOW"]]
    low_events = [v for v in values if THRESHOLDS["CRITICAL_LOW"] <= v < THRESHOLDS["LOW"]]

    if critical_events:
        alerts.append({
            "level": "CRITICAL",
            "message": f"发现{len(critical_events)}次严重低血糖事件（<3.0 mmol/L）！",
            "values": critical_events
        })
    if low_events:
        alerts.append({
            "level": "WARNING",
            "message": f"发现{len(low_events)}次低血糖事件（3.0–3.9 mmol/L）",
            "values": low_events
        })

    # 高血糖事件
    high_alert_events = [v for v in values if v > THRESHOLDS["HIGH_ALERT"]]
    high_warn_events = [v for v in values if THRESHOLDS["HIGH_WARNING"] < v <= THRESHOLDS["HIGH_ALERT"]]

    if high_alert_events:
        alerts.append({
            "level": "HIGH_ALERT",
            "message": f"发现{len(high_alert_events)}次严重高血糖事件（>16.7 mmol/L）！",
            "values": high_alert_events
        })
    if high_warn_events:
        alerts.append({
            "level": "HIGH_WARNING",
            "message": f"发现{len(high_warn_events)}次血糖偏高事件（10.0–16.7 mmol/L）",
            "values": high_warn_events
        })

    # 酮症风险（连续3次 > 13.9）
    recent3 = db.get_glucose_last_n(3)
    if len(recent3) >= 3 and all(r["value"] > THRESHOLDS["KETOSIS_RISK"] for r in recent3):
        alerts.append({
            "level": "KETOSIS",
            "message": "连续3次血糖>13.9 mmol/L，酮症酸中毒风险！请立即检测尿酮/血酮。"
        })

    mean_v = sum(values) / len(values) if values else 0

    overall = "NORMAL"
    if any(a["level"] == "CRITICAL" for a in alerts):
        overall = "CRITICAL"
    elif any(a["level"] in ("HIGH_ALERT", "KETOSIS") for a in alerts):
        overall = "HIGH_ALERT"
    elif any(a["level"] in ("WARNING", "HIGH_WARNING") for a in alerts):
        overall = "WARNING"

    return {
        "period_hours": hours,
        "total_readings": len(records),
        "mean_glucose": round(mean_v, 2),
        "overall_status": overall,
        "alerts": alerts,
        "summary": f"过去{hours}小时共{len(records)}次读数，均值{mean_v:.1f} mmol/L，发现{len(alerts)}个风险事件。"
    }


def tool_analyze_patterns(days: int = 14) -> dict:
    hours = days * 24
    glucose = db.get_glucose(hours)
    meals = db.get_meals(hours)
    meds = db.get_meds(hours)
    exercises = db.get_exercises(hours)

    if not glucose:
        return {"message": f"最近{days}天暂无足够数据进行模式分析。"}

    patterns = []
    hypotheses = []

    # 黎明现象检测：空腹血糖 vs 睡前血糖
    fasting = [r for r in glucose if r["type"] == "fasting"]
    bedtime = [r for r in glucose if r["type"] == "bedtime"]
    if fasting and bedtime:
        avg_fasting = sum(r["value"] for r in fasting) / len(fasting)
        avg_bedtime = sum(r["value"] for r in bedtime) / len(bedtime)
        if avg_fasting > avg_bedtime + 1.5:
            patterns.append({
                "name": "黎明现象",
                "detected": True,
                "detail": (
                    f"空腹均值（{avg_fasting:.1f}）比睡前均值（{avg_bedtime:.1f}）"
                    f"高 {avg_fasting - avg_bedtime:.1f} mmol/L，提示黎明现象存在。"
                ),
                "suggestion": "建议与医生讨论，可能需要调整睡前基础胰岛素或就寝前加餐方案。"
            })
        else:
            patterns.append({"name": "黎明现象", "detected": False})

    # 餐后峰值分析
    post_meal = [r for r in glucose if r["type"] == "post_meal"]
    if post_meal:
        high_post = [r for r in post_meal if r["value"] > 10.0]
        if high_post:
            patterns.append({
                "name": "餐后峰值过高",
                "detected": True,
                "detail": f"{len(high_post)}/{len(post_meal)}次餐后2h血糖>10.0 mmol/L",
                "suggestion": "餐后步行15-30分钟可有效降低餐后峰值。检查高GI食物摄入情况。"
            })

    # 运动应激分析
    if exercises:
        high_intensity = [e for e in exercises if e["intensity"] == "high"]
        if high_intensity:
            hypotheses.append(
                f"您有{len(high_intensity)}次高强度运动记录，"
                "高强度运动可能导致运动后血糖先升后降，"
                "建议在高强度运动前后各测一次血糖。"
            )

    # 漏服用药相关性
    missed_meds = [m for m in meds if m["taken"] == 0]
    if missed_meds:
        hypotheses.append(
            f"检测到{len(missed_meds)}次漏服记录。"
            "漏服降糖药与血糖升高密切相关，建议设置用药提醒。"
        )

    # 碳水摄入分析
    high_carb_meals = [m for m in meals if m["carbs_g"] > 60]
    if high_carb_meals:
        hypotheses.append(
            f"有{len(high_carb_meals)}次高碳水饮食（>60g），"
            "建议控制每餐碳水在45-60g以内，优先选择低GI食物。"
        )

    return {
        "period_days": days,
        "patterns_detected": patterns,
        "causal_hypotheses": hypotheses,
        "data_summary": {
            "glucose_readings": len(glucose),
            "meal_records": len(meals),
            "medication_records": len(meds),
            "exercise_records": len(exercises),
        }
    }


def tool_generate_report(days: int = 7, report_name: str = "") -> dict:
    hours = days * 24
    glucose = db.get_glucose(hours)
    meals = db.get_meals(hours)
    meds = db.get_meds(hours)
    exercises = db.get_exercises(hours)

    now_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    prefix = report_name.strip() or f"diabetes_report_{now_str}"
    txt_path = REPORTS_DIR / f"{prefix}.txt"
    html_path = REPORTS_DIR / f"{prefix}.html"

    # ── 统计数据 ──────────────────────────────────────────
    values = [r["value"] for r in glucose]
    mean_v = sum(values) / len(values) if values else 0
    std_v = _safe_std(values)

    tir_n = sum(1 for v in values if THRESHOLDS["LOW"] <= v <= THRESHOLDS["HIGH_WARNING"])
    tbr_n = sum(1 for v in values if v < THRESHOLDS["LOW"])
    tar_n = sum(1 for v in values if v > THRESHOLDS["HIGH_WARNING"])
    total_g = len(values)

    tir_pct = round(tir_n / total_g * 100, 1) if total_g else 0
    tbr_pct = round(tbr_n / total_g * 100, 1) if total_g else 0
    tar_pct = round(tar_n / total_g * 100, 1) if total_g else 0

    # ASCII TIR 条形图
    def tir_bar(pct: float, label: str, ch: str = "█") -> str:
        filled = int(pct / 100 * 30)
        return f"{label:8s} [{ch * filled}{' ' * (30 - filled)}] {pct:.1f}%"

    tir_chart = (
        tir_bar(tir_pct, "TIR  ✅", "█") + "\n" +
        tir_bar(tar_pct, "TAR  📈", "▓") + "\n" +
        tir_bar(tbr_pct, "TBR  ⚠️ ", "░")
    )

    # 用药依从性
    taken_n = sum(1 for m in meds if m["taken"])
    total_m = len(meds)
    adherence = round(taken_n / total_m * 100, 1) if total_m else 100.0

    # 碳水趋势（按天统计）
    carb_by_day: dict[str, float] = {}
    for m in meals:
        day = m["ts"][:10]
        carb_by_day[day] = carb_by_day.get(day, 0) + m["carbs_g"]

    # ── TXT 报告 ──────────────────────────────────────────
    txt_content = f"""
╔══════════════════════════════════════════════════════════════╗
║         糖尿病管理报告 — 糖小智 AI 健康助手                    ║
╚══════════════════════════════════════════════════════════════╝
生成时间: {datetime.now().strftime("%Y-%m-%d %H:%M")}
报告周期: 最近 {days} 天

━━━ 一、血糖统计 ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
记录次数: {total_g} 次
平均血糖: {mean_v:.2f} mmol/L
标准差:   {std_v:.2f} mmol/L

血糖时间分布（TIR 图）:
{tir_chart}

━━━ 二、用药依从性 ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
用药记录: {total_m} 次 | 已服用: {taken_n} 次
依从性:   {adherence:.1f}%
{"✅ 用药依从性良好" if adherence >= 90 else "⚠️ 存在漏服情况，请注意按时用药"}

━━━ 三、饮食碳水趋势 ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
记录饮食: {len(meals)} 次
""".strip()

    for day, carbs in sorted(carb_by_day.items()):
        filled = int(min(carbs, 300) / 300 * 20)
        txt_content += f"\n{day}: [{'█' * filled}{'░' * (20 - filled)}] {carbs:.0f}g"

    txt_content += f"""

━━━ 四、运动记录 ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
运动次数: {len(exercises)} 次
总运动时长: {sum(e['duration_min'] for e in exercises)} 分钟

━━━ 医疗声明 ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
本报告由AI辅助生成，仅供参考，不构成医疗建议。
重要医疗决策请咨询您的主治医生。
"""

    txt_path.write_text(txt_content, encoding="utf-8")

    # ── HTML 报告 ─────────────────────────────────────────
    carb_rows = "".join(
        f"<tr><td>{day}</td><td>{carbs:.0f}g</td>"
        f"<td><div style='background:#4CAF50;width:{min(carbs/300*200,200):.0f}px;height:16px'></div></td></tr>"
        for day, carbs in sorted(carb_by_day.items())
    )

    html_content = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head><meta charset="UTF-8">
<title>糖尿病管理报告</title>
<style>
  body{{font-family:'Microsoft YaHei',sans-serif;max-width:800px;margin:40px auto;padding:0 20px;background:#f5f5f5}}
  h1{{color:#d32f2f;border-bottom:3px solid #d32f2f;padding-bottom:10px}}
  h2{{color:#1565C0;margin-top:24px}}
  .card{{background:#fff;border-radius:8px;padding:20px;margin:16px 0;box-shadow:0 2px 4px rgba(0,0,0,.1)}}
  .tir-bar{{display:flex;align-items:center;margin:8px 0}}
  .tir-label{{width:80px;font-weight:bold}}
  .bar-container{{flex:1;background:#eee;border-radius:4px;height:24px;overflow:hidden}}
  .bar-fill{{height:100%;border-radius:4px;display:flex;align-items:center;padding-left:8px;color:#fff;font-size:14px}}
  table{{width:100%;border-collapse:collapse}}
  th,td{{padding:8px 12px;border:1px solid #ddd;text-align:left}}
  th{{background:#1565C0;color:#fff}}
  tr:nth-child(even){{background:#f9f9f9}}
  .disclaimer{{background:#fff3e0;border-left:4px solid #ff9800;padding:12px 16px;margin-top:24px}}
</style>
</head>
<body>
<h1>🩺 糖尿病管理报告 — 糖小智 AI</h1>
<p>生成时间：{datetime.now().strftime("%Y-%m-%d %H:%M")} | 报告周期：最近 {days} 天</p>

<div class="card">
<h2>📊 血糖统计</h2>
<p>记录次数：<strong>{total_g}</strong> 次 | 平均血糖：<strong>{mean_v:.2f} mmol/L</strong> | 标准差：<strong>{std_v:.2f}</strong></p>
<div class="tir-bar">
  <span class="tir-label">TIR ✅</span>
  <div class="bar-container">
    <div class="bar-fill" style="width:{tir_pct}%;background:#4CAF50">{tir_pct}%</div>
  </div>
</div>
<div class="tir-bar">
  <span class="tir-label">TAR 📈</span>
  <div class="bar-container">
    <div class="bar-fill" style="width:{tar_pct}%;background:#FF9800">{tar_pct}%</div>
  </div>
</div>
<div class="tir-bar">
  <span class="tir-label">TBR ⚠️</span>
  <div class="bar-container">
    <div class="bar-fill" style="width:{tbr_pct}%;background:#F44336">{tbr_pct}%</div>
  </div>
</div>
</div>

<div class="card">
<h2>💊 用药依从性</h2>
<p>记录 <strong>{total_m}</strong> 次 | 已服 <strong>{taken_n}</strong> 次 | 依从性 <strong>{adherence:.1f}%</strong></p>
</div>

<div class="card">
<h2>🥗 每日碳水摄入</h2>
<table>
<tr><th>日期</th><th>碳水(g)</th><th>可视化</th></tr>
{carb_rows if carb_rows else '<tr><td colspan="3">暂无数据</td></tr>'}
</table>
</div>

<div class="card">
<h2>🏃 运动记录</h2>
<p>共 <strong>{len(exercises)}</strong> 次 | 总时长 <strong>{sum(e['duration_min'] for e in exercises)}</strong> 分钟</p>
</div>

<div class="disclaimer">
⚕️ <strong>医疗声明</strong>：本报告由AI辅助生成，仅供参考，不构成医疗建议。重要医疗决策请咨询您的主治医生。
</div>
</body>
</html>"""

    html_path.write_text(html_content, encoding="utf-8")

    return {
        "txt_path": str(txt_path),
        "html_path": str(html_path),
        "summary": {
            "days": days,
            "glucose_readings": total_g,
            "mean_glucose": round(mean_v, 2),
            "tir_percent": tir_pct,
            "medication_adherence": adherence,
        },
        "message": f"报告已生成！\nTXT: {txt_path}\nHTML: {html_path}"
    }


def tool_get_emergency_protocol(situation: str) -> dict:
    protocols = {
        "mild_hypo": {
            "title": "轻度低血糖处理（3.0–3.9 mmol/L）",
            "severity": "WARNING",
            "steps": [
                "1️⃣ 立即停止运动或任何活动",
                "2️⃣ 补充 15g 快速碳水化合物：",
                "   • 3~4片葡萄糖片（首选）",
                "   • 或 半杯（约125mL）纯果汁",
                "   • 或 1大勺（15g）蜂蜜或砂糖",
                "   • 或 普通可乐/雪碧约150mL",
                "3️⃣ 保持坐姿或卧姿，告知身边人",
                "4️⃣ 15分钟后复测血糖",
                "5️⃣ 若仍 <3.9 mmol/L，重复补充15g碳水并再等15分钟",
                "6️⃣ 血糖恢复后，若距下一餐>1小时，补充含蛋白质的零食",
            ],
            "do_not": [
                "❌ 不要独自驾车",
                "❌ 不要继续运动",
                "❌ 不要过度进食（会导致血糖反弹）",
            ]
        },
        "severe_hypo": {
            "title": "严重低血糖处理（< 3.0 mmol/L 或意识改变）",
            "severity": "CRITICAL",
            "steps": [
                "🚨 立即拨打 120（急救电话）！",
                "1️⃣ 若患者清醒：立即给予葡萄糖凝胶或糖水",
                "2️⃣ 若患者意识不清或无法吞咽：",
                "   • 切勿喂食任何液体或固体（窒息风险）",
                "   • 将患者侧卧（防止误吸）",
                "   • 若备有胰高血糖素急救包：立即注射",
                "3️⃣ 保持患者温暖，监测呼吸",
                "4️⃣ 等待急救人员到达，记录发作时间",
            ],
            "do_not": [
                "❌ 意识不清时绝对不要喂食！",
                "❌ 不要让患者独处",
                "❌ 不要等待观察，立即呼救",
            ]
        },
        "hyperglycemia": {
            "title": "高血糖处理（> 16.7 mmol/L）",
            "severity": "HIGH_ALERT",
            "steps": [
                "1️⃣ 大量饮水（无糖），每小时约250mL",
                "2️⃣ 检查是否有酮症症状：",
                "   • 恶心、呕吐",
                "   • 腹痛",
                "   • 呼吸有水果/烂苹果气味",
                "   • 极度口渴、尿频",
                "3️⃣ 若有条件，检测尿酮或血酮",
                "4️⃣ 检查用药是否遗漏",
                "5️⃣ 避免高碳水饮食和剧烈运动（可能加重酮症）",
                "6️⃣ 每2小时复测血糖",
                "7️⃣ 若血糖>20 mmol/L或出现酮症症状，立即就医",
            ],
            "when_to_call_911": "血糖>20且有酮症症状时请立即拨打120",
        },
        "dka": {
            "title": "糖尿病酮症酸中毒（DKA）处理",
            "severity": "CRITICAL",
            "steps": [
                "🚨 立即拨打 120！DKA是危及生命的急症！",
                "",
                "DKA 识别症状：",
                "• 血糖 >13.9 mmol/L（多次持续）",
                "• 血酮 >3.0 mmol/L 或尿酮强阳性(++)以上",
                "• 恶心、呕吐、腹痛",
                "• 呼吸深快（Kussmaul呼吸）",
                "• 呼气有烂苹果味",
                "• 意识模糊",
                "",
                "等待急救期间：",
                "• 保持患者清醒，侧卧位",
                "• 若清醒可小口饮用无糖水",
                "• 记录症状开始时间和近期血糖值",
                "• 准备好用药记录带去医院",
            ],
            "critical_note": "⚠️ 请勿自行处理DKA，必须立即住院治疗！",
        }
    }

    protocol = protocols.get(situation)
    if not protocol:
        return {"error": f"未知情景：{situation}"}

    return protocol


# ═══════════════════════════════════════════════════════════════════════════════
# 工具分发器
# ═══════════════════════════════════════════════════════════════════════════════

def execute_tool(name: str, input_data: dict) -> str:
    """执行工具并返回 JSON 字符串结果"""
    try:
        if name == "record_glucose":
            result = tool_record_glucose(**input_data)
        elif name == "analyze_glucose":
            result = tool_analyze_glucose(**input_data)
        elif name == "record_meal":
            result = tool_record_meal(**input_data)
        elif name == "record_medication":
            result = tool_record_medication(**input_data)
        elif name == "record_exercise":
            result = tool_record_exercise(**input_data)
        elif name == "assess_risk":
            result = tool_assess_risk(**input_data)
        elif name == "analyze_patterns":
            result = tool_analyze_patterns(**input_data)
        elif name == "generate_report":
            result = tool_generate_report(**input_data)
        elif name == "get_emergency_protocol":
            result = tool_get_emergency_protocol(**input_data)
        else:
            result = {"error": f"未知工具：{name}"}
    except Exception as e:
        result = {"error": f"工具执行出错：{str(e)}"}

    return json.dumps(result, ensure_ascii=False, indent=2)


# ── OpenAI 格式工具定义（供 DeepSeek / OpenAI 兼容 API 使用）─────────────────
def _to_openai_tools(tools: list) -> list:
    return [
        {
            "type": "function",
            "function": {
                "name": t["name"],
                "description": t["description"],
                "parameters": t["input_schema"],
            },
        }
        for t in tools
    ]

OPENAI_TOOLS = _to_openai_tools(TOOLS)
