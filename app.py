"""
app.py — 糖小智 Streamlit 图形界面
双击 "启动糖小智.bat" 或 "launcher.pyw" 打开应用
"""

import json
import os
import subprocess
import sys
import threading
import time
from datetime import datetime
from pathlib import Path

import streamlit as st
from openai import OpenAI

import db
import email_service
from tools import OPENAI_TOOLS, execute_tool, THRESHOLDS, REPORTS_DIR

# ══════════════════════════════════════════════════════════════
# 0. 会话监控：浏览器全部关闭后自动退出进程
# ══════════════════════════════════════════════════════════════
_monitor_started = False


def _session_monitor() -> None:
    """后台守护线程：检测 Streamlit 活跃会话数，
    全部关闭并持续 60 秒后自动退出整个进程。"""
    time.sleep(15)          # 等待 Streamlit 完全启动
    grace = 0
    while True:
        time.sleep(5)
        try:
            from streamlit.runtime import get_instance  # noqa: PLC0415
            runtime = get_instance()
            if runtime is None:
                grace = 0
                continue
            active = runtime._session_mgr.list_active_sessions()
            if len(active) == 0:
                grace += 5
                if grace >= 60:          # 60 秒无活跃会话 → 退出
                    os._exit(0)
            else:
                grace = 0
        except Exception:
            grace = 0


def _start_monitor() -> None:
    """确保会话监控线程只启动一次。"""
    global _monitor_started
    if _monitor_started:
        return
    _monitor_started = True
    t = threading.Thread(target=_session_monitor, daemon=True, name="txz-monitor")
    t.start()


# ══════════════════════════════════════════════════════════════
# 1. 页面配置（必须是第一个 st 调用）
# ══════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="糖小智 · 糖尿病管理助手",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="collapsed",
)

db.init_db()
_start_monitor()   # 启动会话监控（浏览器关闭后自动退出）

# ══════════════════════════════════════════════════════════════
# 2. 自定义样式
# ══════════════════════════════════════════════════════════════
st.markdown("""
<style>
#MainMenu, footer, header { visibility: hidden; }

/* 完全隐藏侧边栏及其切换按钮 */
[data-testid="stSidebar"],
[data-testid="stSidebarCollapsedControl"],
[data-testid="stSidebarCollapseButton"],
section[data-testid="stSidebar"] { display: none !important; }

[data-testid="stSidebar"] > div:first-child {
    background: linear-gradient(180deg, #1a237e 0%, #283593 100%);
}
[data-testid="stSidebar"] * { color: #e8eaf6 !important; }
[data-testid="stSidebar"] .stRadio [role="radiogroup"] label {
    background: rgba(255,255,255,0.08);
    border-radius: 8px;
    padding: 8px 12px;
    margin: 3px 0;
    font-size: 15px;
    transition: background 0.2s;
}
[data-testid="stSidebar"] .stRadio [role="radiogroup"] label:hover {
    background: rgba(255,255,255,0.18);
}
[data-testid="stMetric"] {
    background: white;
    border-radius: 12px;
    padding: 14px 18px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.08);
}
[data-testid="stMetricLabel"] { font-size: 13px; color: #555; }
[data-testid="stMetricValue"] { font-size: 26px; font-weight: 700; }
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# 3. System Prompt
# ══════════════════════════════════════════════════════════════
SYSTEM_PROMPT = """你是"糖小智"，一位专业、温暖、细心的中文糖尿病全周期管理 AI 助手。

【核心规则】
1. 用户提到任何血糖数值时，必须立即调用 record_glucose 工具记录。
2. 用户描述头晕、出汗、心悸、颤抖、腹痛等症状时，立即调用 assess_risk 评估风险。
3. 严重低血糖（<3.0）或 DKA 症状，调用 get_emergency_protocol 并明确告知"立即拨打120"。
4. 不提供具体药物剂量建议（只记录用户自述的剂量）。
5. 重要医疗决策提示"请咨询您的主治医生"。

【对话风格】
- 使用中文，语气温暖专业。
- 回答简洁，避免过度术语。
- 每次记录后给出实用建议。
- 紧急情况语气严肃直接，清晰传达急救步骤。

【功能】
可帮助：记录血糖/饮食/用药/运动，风险评估，行为模式分析，生成医生报告。

【安全声明】
本助手提供的信息仅供参考，不构成医疗诊断。紧急情况请立即拨打120。"""

# ══════════════════════════════════════════════════════════════
# 4. 后台提醒调度器（每分钟检查一次）
# ══════════════════════════════════════════════════════════════
@st.cache_resource
def _start_reminder_scheduler():
    """单例后台线程：每分钟检查提醒并发送邮件"""
    def _worker():
        while True:
            try:
                now = datetime.now()
                dow = now.isoweekday()  # 1=周一 … 7=周日
                for r in db.get_reminders():
                    if not r["enabled"]:
                        continue
                    if r["hour"] != now.hour or r["minute"] != now.minute:
                        continue
                    days = [
                        int(d) for d in r["days_of_week"].split(",")
                        if d.strip().isdigit()
                    ]
                    if dow not in days:
                        continue
                    if email_service.is_configured():
                        email_service.send_reminder(
                            r["name"], r["message"] or r["name"]
                        )
            except Exception:
                pass
            time.sleep(60)

    t = threading.Thread(target=_worker, daemon=True)
    t.start()
    return t

_start_reminder_scheduler()  # 应用启动时注册

# ══════════════════════════════════════════════════════════════
# 5. Session State 初始化
# ══════════════════════════════════════════════════════════════
def _init_state():
    defaults = {
        "api_messages": [],
        "chat_display": [],
        "api_key":      os.environ.get("DEEPSEEK_API_KEY", ""),
        "ds_model":     "deepseek-chat",
        "page":         "🏠 主页",
        # 个人信息
        "patient_name":    "",
        "patient_age":     30,
        "user_height":     170,
        "user_weight":     65,
        "user_gender":     "男",
        "patient_address": "",
        "patient_medical_history": "",
        "patient_allergies": "",
        # 风险评估结果缓存
        "risk_tool_res":        None,
        "risk_ai_text":         None,
        # 数据分析结果缓存
        "glucose_stats_result": None,
        "pattern_result":       None,
        # 就医指南缓存
        "hospital_search_result": None,
        "medical_rec_result":     None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

    # 从 config.json 加载已保存的个人档案（每个会话只加载一次）
    if not st.session_state.get("_profile_loaded"):
        cfg = email_service.load_config()
        profile = cfg.get("profile", {})
        profile_keys = (
            "patient_name", "patient_age", "user_height", "user_weight",
            "user_gender", "patient_address",
            "patient_medical_history", "patient_allergies",
        )
        for k in profile_keys:
            if k in profile:
                st.session_state[k] = profile[k]
        st.session_state["_profile_loaded"] = True

_init_state()

# ══════════════════════════════════════════════════════════════
# 6. 辅助函数
# ══════════════════════════════════════════════════════════════

def get_client():
    key = st.session_state.api_key or os.environ.get("DEEPSEEK_API_KEY", "")
    if not key:
        return None
    return OpenAI(api_key=key, base_url="https://api.deepseek.com")


TOOL_LABELS = {
    "record_glucose":         "记录血糖",
    "analyze_glucose":        "分析血糖",
    "record_meal":            "记录饮食",
    "record_medication":      "记录用药",
    "record_exercise":        "记录运动",
    "assess_risk":            "评估风险",
    "analyze_patterns":       "分析模式",
    "generate_report":        "生成报告",
    "get_emergency_protocol": "获取急救方案",
}

TYPE_MAP = {
    "空腹": "fasting",
    "餐前": "pre_meal",
    "餐后": "post_meal",
    "睡前": "bedtime",
    "随机": "random",
}
TYPE_MAP_ZH = {v: k for k, v in TYPE_MAP.items()}


def _glucose_color(v: float) -> str:
    if v < THRESHOLDS["CRITICAL_LOW"]:  return "🔴"
    if v < THRESHOLDS["LOW"]:           return "🟠"
    if v <= THRESHOLDS["HIGH_WARNING"]: return "🟢"
    if v <= THRESHOLDS["HIGH_ALERT"]:   return "🟡"
    return "🔴"


def render_glucose_alert(result: dict):
    level   = result.get("risk_level", "NORMAL")
    value   = result.get("value", 0)
    action  = result.get("immediate_action", "")
    ketosis = result.get("ketosis_warning", "")
    if level == "CRITICAL":
        st.error(f"**🚨 严重低血糖！{value} mmol/L**\n\n{action}")
    elif level == "WARNING":
        st.warning(f"**⚠️ 低血糖 {value} mmol/L**\n\n{action or '立即补充15g碳水，15分钟后复测。'}")
    elif level == "HIGH_ALERT":
        st.error(f"**🔴 严重高血糖！{value} mmol/L**\n\n{action}")
    elif level == "HIGH_WARNING":
        st.warning(f"**📈 血糖偏高 {value} mmol/L** — 多饮水，监测症状。")
    if ketosis:
        st.error(f"**⚠️ 酮症风险：** {ketosis}")


def render_risk_alerts(result: dict):
    for alert in result.get("alerts", []):
        lv  = alert.get("level", "")
        msg = alert.get("message", "")
        if lv == "CRITICAL":                    st.error(f"🚨 {msg}")
        elif lv in ("HIGH_ALERT", "KETOSIS"):   st.error(f"🔴 {msg}")
        elif lv in ("WARNING", "HIGH_WARNING"): st.warning(f"⚠️ {msg}")


def glucose_chart(records: list):
    """Plotly 血糖趋势图（带风险色带）"""
    try:
        import plotly.graph_objects as go
    except ImportError:
        return None
    if not records:
        return None

    times  = [r["ts"]    for r in records]
    values = [r["value"] for r in records]
    types  = [r["type"]  for r in records]
    colors = {
        "fasting":   "#1E88E5",
        "pre_meal":  "#43A047",
        "post_meal": "#FB8C00",
        "bedtime":   "#8E24AA",
        "random":    "#9E9E9E",
    }

    fig = go.Figure()
    fig.add_hrect(y0=0, y1=THRESHOLDS["CRITICAL_LOW"],
                  fillcolor="rgba(229,57,53,.12)",  line_width=0)
    fig.add_hrect(y0=THRESHOLDS["CRITICAL_LOW"], y1=THRESHOLDS["LOW"],
                  fillcolor="rgba(255,152,0,.12)", line_width=0)
    fig.add_hrect(y0=THRESHOLDS["LOW"], y1=THRESHOLDS["HIGH_WARNING"],
                  fillcolor="rgba(67,160,71,.10)", line_width=0,
                  annotation_text="目标范围", annotation_position="top left",
                  annotation_font_color="#43A047")
    fig.add_hrect(y0=THRESHOLDS["HIGH_WARNING"], y1=THRESHOLDS["HIGH_ALERT"],
                  fillcolor="rgba(255,152,0,.12)", line_width=0)
    fig.add_hrect(y0=THRESHOLDS["HIGH_ALERT"], y1=30,
                  fillcolor="rgba(229,57,53,.12)", line_width=0)
    fig.add_hline(y=THRESHOLDS["LOW"],          line_dash="dot", line_color="#FB8C00",
                  annotation_text="3.9",  annotation_position="right")
    fig.add_hline(y=THRESHOLDS["HIGH_WARNING"], line_dash="dot", line_color="#FB8C00",
                  annotation_text="10.0", annotation_position="right")

    for t, color in colors.items():
        idx = [i for i, ty in enumerate(types) if ty == t]
        if not idx:
            continue
        tx = [times[i]  for i in idx]
        ty = [values[i] for i in idx]
        mode = "markers+lines" if len(tx) > 1 else "markers"
        fig.add_trace(go.Scatter(
            x=tx, y=ty, mode=mode, name=TYPE_MAP_ZH.get(t, t),
            marker=dict(size=8, color=color, line=dict(width=1, color="white")),
            line=dict(color=color, width=2),
            hovertemplate=f"<b>{TYPE_MAP_ZH.get(t,t)}</b><br>%{{y:.1f}} mmol/L<br>%{{x}}<extra></extra>",
        ))

    fig.update_layout(
        height=300,
        margin=dict(l=10, r=80, t=30, b=30),
        xaxis_title=None,
        yaxis_title="mmol/L",
        yaxis=dict(range=[0, max(max(values) * 1.15, 14)]),
        legend=dict(orientation="h", y=-0.15, x=0),
        hovermode="x unified",
        plot_bgcolor="white",
        paper_bgcolor="white",
    )
    return fig


def _matplotlib_chart(records):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        values = [r["value"] for r in records[-30:]]
        fig, ax = plt.subplots(figsize=(10, 3))
        ax.fill_between(range(len(values)), THRESHOLDS["LOW"], THRESHOLDS["HIGH_WARNING"],
                        alpha=0.1, color="green")
        ax.plot(values, marker="o", ms=4, lw=2, color="#1E88E5")
        ax.axhline(THRESHOLDS["LOW"],          ls="--", color="orange", lw=1)
        ax.axhline(THRESHOLDS["HIGH_WARNING"], ls="--", color="orange", lw=1)
        ax.set_ylabel("mmol/L")
        ax.grid(True, alpha=0.3)
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()
    except Exception:
        st.line_chart([r["value"] for r in records[-10:]])


def quick_ai_estimate(prompt: str) -> str:
    """轻量单次 AI 调用，用于 GI / 卡路里等快速估算（始终用 deepseek-chat）"""
    client = get_client()
    if not client:
        return "⚠️ 请先配置 DeepSeek API Key"
    try:
        resp = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system",
                 "content": "你是专业的营养与运动科学顾问，回答简洁准确，使用中文。"},
                {"role": "user", "content": prompt},
            ],
            max_tokens=300,
            stream=False,
        )
        return resp.choices[0].message.content.strip()
    except Exception as e:
        return f"⚠️ 估算失败：{e}"


def _show_report_links(res: dict):
    txt  = res.get("txt_path",  "")
    html = res.get("html_path", "")
    if txt and Path(txt).exists():
        st.download_button("⬇️ 下载 TXT 报告",
                           Path(txt).read_text(encoding="utf-8").encode("utf-8"),
                           Path(txt).name, "text/plain", key=f"dl_txt_{txt}")
    if html and Path(html).exists():
        st.download_button("⬇️ 下载 HTML 报告",
                           Path(html).read_text(encoding="utf-8").encode("utf-8"),
                           Path(html).name, "text/html", key=f"dl_html_{html}")


# ══════════════════════════════════════════════════════════════
# 7. Agent 循环（流式版）
# ══════════════════════════════════════════════════════════════
def agent_loop(client) -> tuple[str, list]:
    """在 st.chat_message 上下文内运行，返回 (final_text, alerts)"""
    text_ph   = st.empty()
    reason_ph = st.empty()
    full_text = ""
    alerts    = []
    model     = st.session_state.get("ds_model", "deepseek-chat")

    # deepseek-reasoner (R1) 不支持工具调用，只做纯对话
    use_tools = (model != "deepseek-reasoner")

    while True:
        messages = [{"role": "system", "content": SYSTEM_PROMPT}] + \
                   st.session_state.api_messages

        cur_text      = ""
        cur_reasoning = ""
        tool_acc      = {}
        finish_reason = None

        try:
            create_kwargs = dict(model=model, messages=messages, stream=True)
            if use_tools:
                create_kwargs["tools"] = OPENAI_TOOLS
            stream = client.chat.completions.create(**create_kwargs)
            for chunk in stream:
                if not chunk.choices:
                    continue
                choice = chunk.choices[0]
                delta  = choice.delta
                if choice.finish_reason:
                    finish_reason = choice.finish_reason

                if delta.content:
                    cur_text += delta.content
                    text_ph.markdown(full_text + cur_text + "▌")

                rc = getattr(delta, "reasoning_content", None)
                if rc:
                    cur_reasoning += rc
                    reason_ph.caption(f"💭 思考中… ({len(cur_reasoning)} 字)")

                if delta.tool_calls:
                    for tc in delta.tool_calls:
                        idx = tc.index
                        if idx not in tool_acc:
                            tool_acc[idx] = {"id": "", "name": "", "arguments": ""}
                        if tc.id:
                            tool_acc[idx]["id"] += tc.id
                        if tc.function:
                            if tc.function.name:
                                tool_acc[idx]["name"] += tc.function.name
                            if tc.function.arguments:
                                tool_acc[idx]["arguments"] += tc.function.arguments

        except Exception as e:
            err = str(e)
            # 常见错误给出中文提示
            if "authentication" in err.lower() or "401" in err:
                tip = "API Key 无效或已过期，请在「设置」中重新填写。"
            elif "rate" in err.lower() or "429" in err:
                tip = "请求过于频繁，请稍等片刻再试。"
            elif "tool" in err.lower() or "function" in err.lower():
                tip = "当前模型不支持工具调用，请在「设置」中切换为 deepseek-chat (V3)。"
            else:
                tip = f"调用失败：{err}"
            text_ph.error(f"⚠️ {tip}")
            return tip, alerts

        reason_ph.empty()
        full_text += cur_text
        text_ph.markdown(full_text)

        if cur_reasoning:
            with st.expander("💭 查看推理过程", expanded=False):
                st.markdown(cur_reasoning)

        asst_msg: dict = {"role": "assistant", "content": cur_text or None}
        if tool_acc:
            asst_msg["tool_calls"] = [
                {
                    "id": tc["id"],
                    "type": "function",
                    "function": {"name": tc["name"], "arguments": tc["arguments"]},
                }
                for tc in tool_acc.values()
            ]
        st.session_state.api_messages.append(asst_msg)

        if not tool_acc or finish_reason == "stop":
            break

        tool_result_msgs = []
        for tc in tool_acc.values():
            label = TOOL_LABELS.get(tc["name"], tc["name"])
            with st.spinner(f"🔧 {label}中…"):
                try:
                    inp = json.loads(tc["arguments"])
                except json.JSONDecodeError:
                    inp = {}
                res_str  = execute_tool(tc["name"], inp)
            res_data = json.loads(res_str)

            if tc["name"] == "record_glucose":
                render_glucose_alert(res_data)
                alerts.append({"type": "glucose", "data": res_data})
            elif tc["name"] == "assess_risk" and res_data.get("alerts"):
                render_risk_alerts(res_data)
                alerts.append({"type": "risk", "data": res_data})
            elif tc["name"] == "generate_report":
                _show_report_links(res_data)
                alerts.append({"type": "report", "data": res_data})

            tool_result_msgs.append({
                "role":        "tool",
                "content":     res_str,
                "tool_call_id": tc["id"],
            })

        st.session_state.api_messages.extend(tool_result_msgs)

    # 裁剪历史（最多40条）
    msgs = st.session_state.api_messages
    if len(msgs) > 40:
        msgs = msgs[-40:]
        while msgs and msgs[0]["role"] != "user":
            msgs = msgs[1:]
        st.session_state.api_messages = msgs

    return full_text, alerts


# ══════════════════════════════════════════════════════════════
# 8. 主页（介绍页）
# ══════════════════════════════════════════════════════════════
def page_home():
    st.markdown("## 🏠 欢迎使用糖小智")
    st.markdown(
        "**糖小智** 是您的 AI 糖尿病全周期管理助手，"
        "帮助您系统跟踪血糖、饮食、运动和用药，实现科学的自我健康管理。"
    )

    # ── 快速健康概览 ──────────────────────────────────────────
    st.divider()
    st.markdown("### 📊 今日快速概览")
    today_str  = datetime.now().strftime("%Y-%m-%d")
    today_g    = [r for r in db.get_glucose(24) if r["ts"][:10] == today_str]
    today_meds = db.get_meds(24)
    taken_n    = sum(1 for m in today_meds if m["taken"])

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        recent = today_g[-1] if today_g else None
        if recent:
            v      = recent["value"]
            status = ("正常" if THRESHOLDS["LOW"] <= v <= THRESHOLDS["HIGH_WARNING"]
                      else ("偏低" if v < THRESHOLDS["LOW"] else "偏高"))
            st.metric("今日最新血糖", f"{v:.1f} mmol/L",
                      f"{_glucose_color(v)} {status}")
        else:
            st.metric("今日最新血糖", "暂无数据")
    with c2:
        st.metric("今日测量次数", f"{len(today_g)} 次")
    with c3:
        st.metric("今日用药记录", f"{len(today_meds)} 条",
                  f"已服 {taken_n} 次" if today_meds else "暂无记录")
    with c4:
        ex_today = db.get_exercises(24)
        total_min = sum(r.get("duration_min", 0) for r in ex_today)
        st.metric("今日运动时长", f"{total_min} 分钟" if total_min else "暂无记录")

    # ── 功能模块介绍 ──────────────────────────────────────────
    st.divider()
    st.markdown("### 📌 功能模块介绍")

    col_l, col_r = st.columns(2)

    with col_l:
        with st.container(border=True):
            st.markdown("#### 📋 记录中心")
            st.markdown("""
**核心数据记录区**，一站式记录您的日常健康数据：

- 📊 **血糖记录** — 记录每次测量数值，实时风险判断与分色提示
- 🥗 **饮食记录** — 记录三餐/加餐，AI 估算 GI 值和餐后血糖涨幅预测
- 💊 **用药记录** — 跟踪药物服用情况，自动统计用药依从性和漏服预警
- 🏃 **运动记录** — 记录运动类型和时长，AI 估算卡路里消耗
- 🏥 **就诊记录** — 保存就诊信息、诊断和医嘱，方便随时查阅
- **顶部仪表盘** — 直观展示最新血糖、7天均值、TIR 和用药依从性
""")

        with st.container(border=True):
            st.markdown("#### 📊 数据分析")
            st.markdown("""
**深度分析**您的健康数据，挖掘隐藏规律：

- 📈 **血糖统计** — 均值、标准差、变异系数、TIR/TAR/TBR 可视化
- 🔍 **行为模式分析** — 识别黎明现象、餐后峰值、运动应激等规律
- 🤖 **AI 综合评估** — 基于全维度数据，AI 给出风险评估与未来趋势预测
""")

        with st.container(border=True):
            st.markdown("#### 📄 生成报告")
            st.markdown("""
**一键生成**专业的健康报告供医生参考：

- 生成涵盖血糖统计、用药依从性、饮食碳水的综合报告
- 支持 **TXT** 和 **HTML** 双格式，可打印或在线查看
- 可直接发送至您的 QQ 邮箱，方便分享给主治医生
""")

    with col_r:
        with st.container(border=True):
            st.markdown("#### 💬 AI 对话")
            st.markdown("""
**与 AI 助手自然对话**，轻松完成记录与咨询：

- 直接说"我的空腹血糖是 6.5"，AI 自动记录并给出建议
- 描述头晕、心悸等症状，AI 立即评估低血糖/高血糖风险
- 严重异常时，AI 提供急救步骤并提示拨打 120
- 支持 DeepSeek V3（快速）和 R1（深度推理）两个模型
""")

        with st.container(border=True):
            st.markdown("#### 🔔 提醒服务")
            st.markdown("""
**定时提醒**，再也不会忘记服药和监测：

- 自定义用药、饮食、运动和就医提醒
- 灵活设置提醒时间和重复星期
- 到时自动发送邮件通知至 QQ 邮箱
- 支持立即发送测试邮件验证配置
""")

        with st.container(border=True):
            st.markdown("#### 🏥 就医指南")
            st.markdown("""
**智能就医辅助**，科学就诊不迷茫：

- 根据您的住址，AI 推荐附近知名医院及内分泌科信息
- 基于个人档案和近期健康数据，生成个性化就医推荐方案
- 提供就诊前准备清单和紧急就医时机建议
""")

    st.caption(
        "💡 提示：首次使用请先在「⚙️ 设置」中配置 DeepSeek API Key，AI 功能才能正常工作。"
    )


# ══════════════════════════════════════════════════════════════
# 9. 记录中心（仪表盘 + 记录，合并页）
# ══════════════════════════════════════════════════════════════
def page_records():
    st.markdown("## 📋 记录中心")
    days = st.slider("显示时间范围（天）", 1, 30, 7, key="records_days")

    records  = db.get_glucose(days * 24)
    values   = [r["value"] for r in records]
    meds_all = db.get_meds(days * 24)
    taken_n  = sum(1 for m in meds_all if m["taken"])

    mean_v    = sum(values) / len(values) if values else None
    tir_n     = sum(1 for v in values if THRESHOLDS["LOW"] <= v <= THRESHOLDS["HIGH_WARNING"])
    tir_pct   = round(tir_n / len(values) * 100) if values else 0
    adherence = round(taken_n / len(meds_all) * 100) if meds_all else None
    recent    = records[-1] if records else None

    # ── 指标行 ────────────────────────────────────────────────
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        if recent:
            v = recent["value"]
            status = "正常" if THRESHOLDS["LOW"] <= v <= THRESHOLDS["HIGH_WARNING"] \
                     else ("偏低" if v < THRESHOLDS["LOW"] else "偏高")
            st.metric("最新血糖", f"{v:.1f} mmol/L", f"{_glucose_color(v)} {status}")
        else:
            st.metric("最新血糖", "暂无数据")
    with c2:
        if mean_v:
            ok = mean_v <= 7.0
            st.metric(f"{days}天均值", f"{mean_v:.1f} mmol/L",
                      "✅ 达标" if ok else "⚠️ 偏高",
                      delta_color="normal" if ok else "inverse")
        else:
            st.metric("7天均值", "暂无数据")
    with c3:
        ok = tir_pct >= 70
        st.metric("目标范围 TIR", f"{tir_pct}%",
                  "✅ 达标" if ok else "⚠️ 需改善",
                  delta_color="normal" if ok else "inverse")
    with c4:
        if adherence is None:
            st.metric("用药依从性", "暂无数据")
        else:
            ok = adherence >= 90
            st.metric("用药依从性", f"{adherence}%",
                      "✅" if ok else "⚠️ 有漏服",
                      delta_color="normal" if ok else "inverse")

    st.divider()

    # ── 血糖趋势 ──────────────────────────────────────────────
    chart_n = st.slider("趋势图显示条数（次）", 0, 200, 50, step=5, key="chart_n_input")
    chart_records = db.get_glucose_last_n(int(chart_n)) if chart_n > 0 else []
    st.markdown(f"**📈 血糖趋势（最近 {chart_n} 次）**")
    if chart_records:
        fig = glucose_chart(chart_records)
        if fig:
            st.plotly_chart(fig, use_container_width=True)
        else:
            _matplotlib_chart(chart_records)
    elif chart_n == 0:
        st.info("条数设为 0，趋势图已隐藏。")
    else:
        st.info("暂无血糖数据，请在下方记录。")

    st.divider()

    # ── 记录区（标签式详细表单）────────────────────────────────
    st.markdown("### ✏️ 记录用户数据")
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 血糖", "🥗 饮食", "💊 用药", "🏃 运动", "🏥 就诊记录"])

    # ── 血糖 ────────────────────────────────────────────────
    with tab1:
        col_form, col_hint = st.columns(2)
        with col_form:
            val   = st.number_input("血糖值 (mmol/L)", 1.0, 33.3, 7.0, 0.1, format="%.1f")
            gtype = st.radio("测量类型",
                             ["空腹", "餐前", "餐后", "睡前", "随机"],
                             horizontal=True, key="g_type_radio")

            # 测量时间
            _now = datetime.now()
            g_date = st.date_input("测量日期", value=_now.date(), key="g_date")
            gc1, gc2 = st.columns(2)
            with gc1:
                g_hour = st.number_input("时", 0, 23, _now.hour, step=1, key="g_hour")
            with gc2:
                g_min  = st.number_input("分", 0, 59, _now.minute, step=5, key="g_min")
            g_ts = f"{g_date} {int(g_hour):02d}:{int(g_min):02d}:00"

            # 餐前/餐后 显示时间偏移输入
            meal_offset_min = None
            if gtype in ("餐前", "餐后"):
                lbl = "距下一餐" if gtype == "餐前" else "餐后时间"
                hc, mc = st.columns(2)
                with hc:
                    off_h = st.number_input(f"{lbl}（小时）", 0, 23, 0,
                                            key="g_off_h", step=1)
                with mc:
                    off_m = st.number_input(f"{lbl}（分钟）", 0, 59, 30,
                                            key="g_off_m", step=15)
                meal_offset_min = int(off_h) * 60 + int(off_m)
                st.caption(
                    f"{'餐前' if gtype == '餐前' else '餐后'} "
                    f"{off_h}h {off_m}min"
                    + (f"（{meal_offset_min}分钟）" if meal_offset_min else "")
                )

            notes     = st.text_input("备注（可选）", key="r_gnotes")
            submitted = st.button("💾 记录血糖", type="primary",
                                  use_container_width=True, key="r_g_sub")
        with col_hint:
            st.markdown("**实时风险判断**")
            if val < THRESHOLDS["CRITICAL_LOW"]:    st.error("🚨 严重低血糖（< 3.0 mmol/L）")
            elif val < THRESHOLDS["LOW"]:            st.warning("⚠️ 低血糖（3.0–3.9 mmol/L）")
            elif val <= THRESHOLDS["HIGH_WARNING"]:  st.success("✅ 目标范围（3.9–10.0 mmol/L）")
            elif val <= THRESHOLDS["HIGH_ALERT"]:    st.warning("📈 血糖偏高（10.0–16.7 mmol/L）")
            else:                                    st.error("🔴 严重高血糖（> 16.7 mmol/L）")
            st.markdown("""
| 区间 | 分类 |
|------|------|
| < 3.0 | 🔴 严重低血糖 |
| 3.0–3.9 | 🟠 低血糖 |
| 3.9–10.0 | 🟢 目标范围 |
| 10.0–16.7 | 🟡 偏高 |
| > 16.7 | 🔴 严重高血糖 |
""")
            st.markdown("---")
            st.markdown("**📋 最近10条血糖**")
            g_hist = db.get_glucose_last_n(10)
            if g_hist:
                for r in reversed(g_hist):
                    v   = r["value"]
                    ts  = r["ts"][5:16]
                    zh  = TYPE_MAP_ZH.get(r["type"], r["type"])
                    off = (f" +{r['meal_offset_min']}min" if r.get("meal_offset_min") else "")
                    note = f" · {r['notes']}" if r.get("notes") else ""
                    st.markdown(
                        f"{_glucose_color(v)} **{v:.1f}** &nbsp;"
                        f"<small>{zh}{off} · {ts}{note}</small>",
                        unsafe_allow_html=True,
                    )
            else:
                st.info("暂无血糖记录")
        if submitted:
            tool_args = {
                "value": val,
                "type":  TYPE_MAP[gtype],
                "notes": notes,
                "ts":    g_ts,
            }
            if meal_offset_min is not None:
                tool_args["meal_offset_min"] = meal_offset_min
            res = json.loads(execute_tool("record_glucose", tool_args))
            render_glucose_alert(res)
            offset_txt = (f"  餐{'前' if gtype == '餐前' else '后'} "
                          f"{meal_offset_min//60}h{meal_offset_min%60}min"
                          if meal_offset_min else "")
            st.success(f"✅ 已记录 {val:.1f} mmol/L（{gtype}{offset_txt}）")
            st.rerun()

    # ── 饮食 ────────────────────────────────────────────────
    with tab2:
        col_form, col_hint = st.columns(2)
        with col_form:
            food   = st.text_input("食物名称/描述", placeholder="如：白米饭150g + 红烧肉")
            carbs  = st.number_input("碳水化合物 (g)", 0.0, 500.0, 50.0, 5.0)
            mtype  = st.selectbox("餐次", ["早餐","午餐","晚餐","加餐"])
            # 进餐时间
            _mnow = datetime.now()
            m_date = st.date_input("进餐日期", value=_mnow.date(), key="m_date")
            mc1, mc2 = st.columns(2)
            with mc1:
                m_hour = st.number_input("时", 0, 23, _mnow.hour, step=1, key="m_hour")
            with mc2:
                m_min  = st.number_input("分", 0, 59, _mnow.minute, step=5, key="m_min")
            m_ts = f"{m_date} {int(m_hour):02d}:{int(m_min):02d}:00"
            mnotes = st.text_input("备注", key="r_mnotes")
            mmap   = {"早餐":"breakfast","午餐":"lunch","晚餐":"dinner","加餐":"snack"}

            col_ai, col_rec = st.columns(2)
            with col_ai:
                if st.button("🤖 AI 估算 GI", use_container_width=True):
                    if not food.strip():
                        st.warning("请先填写食物名称")
                    else:
                        with st.spinner("AI 估算中…"):
                            ans = quick_ai_estimate(
                                f"食物：{food}，碳水化合物约{carbs:.0f}g，餐次：{mtype}。\n"
                                "请判断这餐食物的整体血糖生成指数（GI）分类，并给出1句建议。\n"
                                "回复格式（严格按此）：\nGI分类：低GI / 中GI / 高GI\n建议：…"
                            )
                        # 解析分类
                        gi_cat = "medium"
                        if "低GI" in ans:  gi_cat = "low"
                        elif "高GI" in ans: gi_cat = "high"
                        st.session_state["meal_gi_cat"]  = gi_cat
                        st.session_state["meal_gi_text"] = ans
                        st.rerun()
            with col_rec:
                m_sub = st.button("💾 记录饮食", type="primary",
                                  use_container_width=True, key="r_m_sub")

            # 显示 AI 估算结果
            if "meal_gi_text" in st.session_state:
                gi_label = {"low":"低GI","medium":"中GI","high":"高GI"}
                gi_cat   = st.session_state.get("meal_gi_cat","medium")
                st.info(f"**AI 估算：{gi_label[gi_cat]}**\n\n{st.session_state['meal_gi_text']}")

        with col_hint:
            st.markdown("**餐后2h预测**")
            gi_cat = st.session_state.get("meal_gi_cat", "medium")
            gi_val = {"low": 40, "medium": 62, "high": 85}[gi_cat]
            gl     = gi_val * carbs / 100
            rise   = carbs * 0.08 * (gi_val / 55)

            # 基准：最近一次血糖
            recent_g = db.get_glucose_last_n(1)
            baseline = recent_g[0]["value"] if recent_g else None
            ca, cb   = st.columns(2)
            ca.metric("血糖负荷 GL", f"{gl:.1f}")
            if baseline:
                predicted = baseline + rise
                cb.metric("餐后2h预测", f"≈ {predicted:.1f} mmol/L",
                          f"基准 {baseline:.1f} + {rise:.1f}")
                if predicted > THRESHOLDS["HIGH_WARNING"]:
                    st.warning("⚠️ 预测餐后血糖偏高，建议餐后散步15–20分钟。")
                elif predicted < THRESHOLDS["LOW"]:
                    st.info("💡 预测餐后血糖偏低，可适当增加碳水摄入。")
                else:
                    st.success("✅ 预测餐后血糖在目标范围内。")
            else:
                cb.metric("餐后预计升幅", f"+{rise:.1f} mmol/L")
                st.info("💡 先记录一次血糖，可获得更精准的餐后预测。")

            if not st.session_state.get("meal_gi_cat"):
                st.caption("点击「🤖 AI 估算 GI」可提高预测精度")

            st.markdown("---")
            st.markdown("**📋 最近10条饮食**")
            meal_records = db.get_meals_last_n(10)
            meal_type_zh = {"breakfast": "早餐", "lunch": "午餐",
                            "dinner": "晚餐", "snack": "加餐"}
            gi_zh = {"low": "低GI", "medium": "中GI", "high": "高GI"}
            if meal_records:
                for r in reversed(meal_records):
                    ts  = r["ts"][5:16]
                    mt  = meal_type_zh.get(r.get("meal_type", ""), r.get("meal_type", ""))
                    gi  = gi_zh.get(r.get("gi", "medium"), "中GI")
                    note = f" · {r['notes']}" if r.get("notes") else ""
                    st.markdown(
                        f"🥗 **{r['food']}** &nbsp;"
                        f"<small>{mt} · {r.get('carbs_g', 0):.0f}g碳水 · {gi} · {ts}{note}</small>",
                        unsafe_allow_html=True,
                    )
            else:
                st.info("暂无饮食记录")

        if m_sub:
            if not food.strip():
                st.error("请填写食物名称")
            else:
                gi_map_en = {"low":"low","medium":"medium","high":"high"}
                execute_tool("record_meal", {
                    "food": food, "carbs_g": carbs,
                    "meal_type": mmap[mtype],
                    "gi": gi_map_en.get(st.session_state.get("meal_gi_cat","medium"),"medium"),
                    "notes": mnotes,
                    "ts": m_ts,
                })
                st.session_state.pop("meal_gi_cat",  None)
                st.session_state.pop("meal_gi_text", None)
                st.success(f"✅ 已记录：{food}")
                st.rerun()

    # ── 用药 ────────────────────────────────────────────────
    with tab3:
        col_form, col_hist = st.columns([1, 1])
        with col_form:
            med_name  = st.text_input("药物名称", placeholder="如：二甲双胍")
            med_dose  = st.text_input("剂量", placeholder="如：500mg × 2片")
            taken     = st.checkbox("已按时服用", value=True)
            # 服药时间
            _mednow = datetime.now()
            med_date = st.date_input("服药日期", value=_mednow.date(), key="med_date")
            medc1, medc2 = st.columns(2)
            with medc1:
                med_hour = st.number_input("时", 0, 23, _mednow.hour, step=1, key="med_hour")
            with medc2:
                med_min  = st.number_input("分", 0, 59, _mednow.minute, step=5, key="med_min")
            med_ts = f"{med_date} {int(med_hour):02d}:{int(med_min):02d}:00"
            med_notes = st.text_input("备注", key="r_mednotes")
            m_sub2    = st.button("💾 记录用药", type="primary",
                                  use_container_width=True, key="r_med_sub")
        if m_sub2:
            if not med_name.strip():
                st.error("请填写药物名称")
            else:
                res = json.loads(execute_tool("record_medication", {
                    "name": med_name, "dose": med_dose,
                    "taken": taken, "notes": med_notes,
                    "ts": med_ts,
                }))
                if res.get("warning"):
                    st.warning(res["warning"])
                else:
                    st.success(res.get("message", "✅ 用药已记录"))
                st.rerun()

        with col_hist:
            st.markdown("**历史用药记录**")
            med_history = db.get_meds(hours=168)
            if not med_history:
                st.info("暂无用药记录")
            else:
                # 依从性统计
                taken_cnt  = sum(1 for r in med_history if r.get("taken", 1))
                missed_cnt = len(med_history) - taken_cnt
                adherence  = round(taken_cnt / len(med_history) * 100)
                c1, c2, c3 = st.columns(3)
                c1.metric("总记录", f"{len(med_history)} 次")
                c2.metric("已服", f"{taken_cnt} 次")
                adh_delta = "✅ 达标" if adherence >= 90 else "⚠️ 偏低"
                c3.metric("依从性", f"{adherence}%", adh_delta,
                          delta_color="normal" if adherence >= 90 else "inverse")

                # 漏服预警（最近 24h 内有 taken=0 的记录）
                missed_24h = [r for r in db.get_meds(hours=24) if not r.get("taken", 1)]
                if missed_24h:
                    names = ", ".join(dict.fromkeys(r["name"] for r in missed_24h))
                    st.error(
                        f"🚨 漏服预警：近24小时有 **{len(missed_24h)}** 次未按时服药"
                        f"（{names}），请注意补服或咨询医生。"
                    )
                elif missed_cnt > 0:
                    st.warning(f"⚠️ 近7天共有 **{missed_cnt}** 次漏服记录，注意用药依从性。")

                st.markdown("---")
                # 展示最近 10 条
                for r in db.get_meds_last_n(10):
                    is_taken  = bool(r.get("taken", 1))
                    taken_icon = "✅ 已服" if is_taken else "❌ 漏服"
                    ts_short   = r["ts"][5:16]
                    dose_txt   = f" · {r['dose']}" if r.get("dose") else ""
                    bg_css = ("background:#fff3f3;border-left:3px solid #e53935;"
                              if not is_taken else "")
                    st.markdown(
                        f"<div style='padding:4px 8px;margin:2px 0;{bg_css}'>"
                        f"{taken_icon} <b>{r['name']}</b>{dose_txt}"
                        f"&nbsp;&nbsp;<small style='color:#888'>{ts_short}</small>"
                        f"</div>",
                        unsafe_allow_html=True,
                    )

    # ── 运动 ────────────────────────────────────────────────
    with tab4:
        col_form, col_hint = st.columns(2)
        with col_form:
            ex_type  = st.text_input("运动类型", placeholder="如：快走、慢跑、游泳")
            duration = st.slider("运动时长（分钟）", 5, 180, 30)
            intens   = st.radio("运动强度", ["低强度","中等强度","高强度"],
                                horizontal=True, index=1)
            # 运动时间
            _exnow = datetime.now()
            ex_date = st.date_input("运动日期", value=_exnow.date(), key="ex_date")
            exc1, exc2 = st.columns(2)
            with exc1:
                ex_hour = st.number_input("时", 0, 23, _exnow.hour, step=1, key="ex_hour")
            with exc2:
                ex_min  = st.number_input("分", 0, 59, _exnow.minute, step=5, key="ex_min")
            ex_ts = f"{ex_date} {int(ex_hour):02d}:{int(ex_min):02d}:00"
            ex_notes = st.text_input("备注", key="r_exnotes")
            imap2    = {"低强度":"low","中等强度":"moderate","高强度":"high"}
            e_sub    = st.button("💾 记录运动", type="primary",
                                 use_container_width=True, key="r_ex_sub")
        with col_hint:
            height = st.session_state.get("user_height", 170)
            weight = st.session_state.get("user_weight", 65)
            gender = st.session_state.get("user_gender", "男")
            if height and weight:
                bmi = weight / ((height / 100) ** 2)
                st.info(f"**个人档案：** {gender} · {height} cm · {weight} kg · BMI {bmi:.1f}")
            else:
                st.warning("请先在「👤 个人档案」中填写身高体重，以获得更准确的卡路里估算。")

            if st.button("🤖 AI 估算卡路里", use_container_width=True, type="primary"):
                if not ex_type.strip():
                    st.warning("请先填写运动类型")
                else:
                    with st.spinner("AI 估算中…"):
                        ans = quick_ai_estimate(
                            f"运动类型：{ex_type}\n时长：{duration} 分钟\n强度：{intens}\n"
                            f"身高：{height} cm，体重：{weight} kg，性别：{gender}\n\n"
                            "请估算本次运动消耗的卡路里（kcal），并简要说明是否存在运动后低血糖风险。\n"
                            "回复格式：\n消耗热量：约 XXX kcal\n低血糖风险：低/中/高\n建议：…（1句话）"
                        )
                    st.session_state["ex_cal_result"] = ans

            if "ex_cal_result" in st.session_state:
                st.info(st.session_state["ex_cal_result"])
            # 历史运动记录
            st.markdown("---")
            st.markdown("**📋 最近10条运动**")
            ex_history = db.get_exercises_last_n(10)
            intens_zh  = {"low": "低强度", "moderate": "中等强度", "high": "高强度"}
            if ex_history:
                for r in reversed(ex_history):
                    ts_e = r["ts"][5:16]
                    inz  = intens_zh.get(r.get("intensity", "moderate"), "中等强度")
                    note = f" · {r['notes']}" if r.get("notes") else ""
                    st.markdown(
                        f"🏃 **{r['type']}** &nbsp;"
                        f"<small>{r.get('duration_min', 0)}分钟 · {inz} · {ts_e}{note}</small>",
                        unsafe_allow_html=True,
                    )
            else:
                st.info("暂无运动记录")

        if e_sub:
            if not ex_type.strip():
                st.error("请填写运动类型")
            else:
                res = json.loads(execute_tool("record_exercise", {
                    "type": ex_type, "duration_min": duration,
                    "intensity": imap2[intens], "notes": ex_notes,
                    "ts": ex_ts,
                }))
                if res.get("advice"):
                    st.info(f"💡 {res['advice']}")
                st.success(f"✅ 已记录：{ex_type} {duration}分钟")
                st.rerun()


    # ── 就诊记录 ────────────────────────────────────────────────
    with tab5:
        col_form, col_list = st.columns([1, 1])

        with col_form:
            st.markdown("**新增就诊记录**")
            v_ts   = st.text_input("就诊时间", value=datetime.now().strftime("%Y-%m-%d %H:%M"),
                                   key="v_ts")
            v_hosp = st.text_input("就诊医院", placeholder="例如：北京协和医院", key="v_hosp")
            v_dept = st.text_input("科室",     placeholder="例如：内分泌科",     key="v_dept")
            v_doc  = st.text_input("接诊医生", placeholder="例如：张医生",       key="v_doc")
            v_diag = st.text_area("诊断结果",  placeholder="例如：2型糖尿病，血糖控制欠佳",
                                  height=70, key="v_diag")
            v_rx   = st.text_area("医嘱 / 处方",
                                  placeholder="例如：二甲双胍0.5g tid，低糖低脂饮食，每日监测血糖",
                                  height=90, key="v_rx")
            v_note = st.text_area("备注",     height=50, key="v_note")
            if st.button("💾 保存就诊记录", type="primary", use_container_width=True):
                if not v_hosp.strip():
                    st.error("请填写就诊医院")
                else:
                    db.insert_visit(
                        ts=v_ts, hospital=v_hosp.strip(),
                        department=v_dept.strip(), doctor=v_doc.strip(),
                        diagnosis=v_diag.strip(), prescription=v_rx.strip(),
                        notes=v_note.strip()
                    )
                    st.success("✅ 就诊记录已保存")
                    st.rerun()

        with col_list:
            st.markdown("**历史就诊记录**")
            visits = db.get_visits(10)
            if not visits:
                st.info("暂无就诊记录，请在左侧添加。")
            for v in visits:
                with st.expander(f"🏥 {v['ts'][:10]}  {v['hospital']}", expanded=False):
                    if v.get("department"):
                        st.markdown(f"**科室：** {v['department']}")
                    if v.get("doctor"):
                        st.markdown(f"**医生：** {v['doctor']}")
                    if v.get("diagnosis"):
                        st.markdown(f"**诊断：** {v['diagnosis']}")
                    if v.get("prescription"):
                        st.markdown(f"**医嘱：**\n\n{v['prescription']}")
                    if v.get("notes"):
                        st.caption(f"备注：{v['notes']}")
                    if st.button("🗑️ 删除", key=f"del_v_{v['id']}", type="secondary"):
                        db.delete_visit(v["id"])
                        st.rerun()


# ══════════════════════════════════════════════════════════════
# 9. AI 对话页
# ══════════════════════════════════════════════════════════════
def page_chat():
    st.markdown("## 💬 与糖小智对话")
    st.caption("直接说出血糖数值、饮食、运动或用药情况，糖小智会自动记录并给出建议。")

    client = get_client()
    if not client:
        st.error("⚙️ 请先在左侧 **设置** 中填写 DeepSeek API Key。")
        return

    # 从快捷按钮传入的待处理消息
    pending = st.session_state.pop("pending_input", None)

    col_btn, _ = st.columns([1, 4])
    with col_btn:
        if st.button("🗑️ 清空对话"):
            st.session_state.chat_display = []
            st.session_state.api_messages = []
            st.rerun()

    # 渲染历史对话
    for msg in st.session_state.chat_display:
        role   = msg["role"]
        avatar = "🩺" if role == "assistant" else "👤"
        with st.chat_message(role, avatar=avatar):
            st.markdown(msg["content"])

    # 处理快捷按钮触发的消息（rerun 后在此执行 agent_loop）
    if pending:
        with st.chat_message("user", avatar="👤"):
            st.markdown(pending)
        st.session_state.chat_display.append({"role": "user", "content": pending})
        st.session_state.api_messages.append({"role": "user", "content": pending})
        with st.chat_message("assistant", avatar="🩺"):
            text, _ = agent_loop(client)
        st.session_state.chat_display.append({"role": "assistant", "content": text})
        st.rerun()
        return

    # 普通输入框
    if user_input := st.chat_input("输入您的血糖值、症状或问题…"):
        with st.chat_message("user", avatar="👤"):
            st.markdown(user_input)
        st.session_state.chat_display.append({"role": "user", "content": user_input})
        st.session_state.api_messages.append({"role": "user", "content": user_input})

        with st.chat_message("assistant", avatar="🩺"):
            text, _ = agent_loop(client)

        st.session_state.chat_display.append({"role": "assistant", "content": text})
        st.rerun()

    if not st.session_state.chat_display:
        st.markdown("---")
        st.markdown("**💡 试试这些：**")
        examples = [
            "我的空腹血糖是 6.5 mmol/L",
            "我午餐吃了白米饭+红烧肉，碳水大概60克",
            "分析最近7天的血糖规律",
            "我刚跑步40分钟，中等强度",
            "生成本周健康报告",
            "我头晕心悸，可能低血糖了",
        ]
        cols = st.columns(3)
        for i, ex in enumerate(examples):
            with cols[i % 3]:
                if st.button(ex, use_container_width=True, key=f"ex_{i}"):
                    st.session_state["pending_input"] = ex
                    st.rerun()


# ══════════════════════════════════════════════════════════════
# 10. 数据分析页
# ══════════════════════════════════════════════════════════════
def page_analysis():
    st.markdown("## 📊 数据分析")

    days = st.slider("分析时间范围（天）", 3, 30, 7)
    col_l, col_r = st.columns(2)

    with col_l:
        st.markdown("### 血糖统计")
        if st.button("📈 运行血糖统计", use_container_width=True, type="primary"):
            with st.spinner("统计中…"):
                res = json.loads(execute_tool("analyze_glucose", {"days": days}))
            st.session_state["glucose_stats_result"] = res

        g_res = st.session_state.get("glucose_stats_result")
        if g_res:
            if "message" in g_res:
                st.info(g_res["message"])
            else:
                c1, c2, c3 = st.columns(3)
                c1.metric("均值",    f"{g_res['mean']:.2f} mmol/L")
                c2.metric("标准差",  f"{g_res['std']:.2f}")
                c3.metric("变异系数", f"{g_res['cv_percent']:.1f}%")
                try:
                    import plotly.graph_objects as go
                    fig = go.Figure(go.Bar(
                        y=["目标范围 TIR ✅", "高血糖 TAR 📈", "低血糖 TBR ⚠️"],
                        x=[g_res["tir_percent"], g_res["tar_percent"], g_res["tbr_percent"]],
                        orientation="h",
                        marker_color=["#43A047","#FB8C00","#E53935"],
                        text=[f"{x:.1f}%" for x in [g_res["tir_percent"],
                              g_res["tar_percent"], g_res["tbr_percent"]]],
                        textposition="auto",
                    ))
                    fig.update_layout(height=200,
                                      margin=dict(l=20,r=20,t=20,b=20),
                                      xaxis_title="%",
                                      plot_bgcolor="white",
                                      paper_bgcolor="white")
                    st.plotly_chart(fig, use_container_width=True)
                except ImportError:
                    st.progress(int(g_res["tir_percent"]),
                                text=f"TIR {g_res['tir_percent']:.0f}%")
                if g_res.get("by_type"):
                    st.markdown("**各类型均值**")
                    for t, s in g_res["by_type"].items():
                        st.text(f"  {t}: 均值 {s['mean']:.1f}  "
                                f"最低 {s['min']:.1f}  最高 {s['max']:.1f}"
                                f"  ({s['count']}次)")
                st.markdown(f"**综合评估：** {g_res.get('assessment', '')}")
                st.text(g_res.get("trend_chart", ""))

    with col_r:
        st.markdown("### 行为模式分析")
        if st.button("🔍 运行模式分析", use_container_width=True, type="primary"):
            with st.spinner("分析中…"):
                res = json.loads(execute_tool("analyze_patterns", {"days": days}))
            st.session_state["pattern_result"] = res

        p_res = st.session_state.get("pattern_result")
        if p_res:
            if "message" in p_res:
                st.info(p_res["message"])
            else:
                for p in p_res.get("patterns_detected", []):
                    if p.get("detected"):
                        st.warning(f"**{p['name']}** — {p.get('detail','')}\n\n"
                                   f"💡 {p.get('suggestion','')}")
                    else:
                        st.success(f"✅ {p['name']}：未检测到异常")
                for h in p_res.get("causal_hypotheses", []):
                    st.info(f"💡 {h}")
                s = p_res.get("data_summary", {})
                st.caption(f"数据基础：血糖{s.get('glucose_readings',0)}条 · "
                           f"饮食{s.get('meal_records',0)}条 · "
                           f"用药{s.get('medication_records',0)}条 · "
                           f"运动{s.get('exercise_records',0)}条")

    st.divider()
    st.markdown("### ⚠️ AI 综合风险评估与趋势预测")

    run_ai = st.button("🤖 AI 综合评估与趋势预测",
                       use_container_width=True, type="primary")

    if run_ai:
        with st.spinner("正在运行规则评估…"):
            res = json.loads(execute_tool("assess_risk", {"hours": days * 24}))
        st.session_state["risk_tool_res"] = res

        # 采集各类数据
        hours           = days * 24
        glucose_records = db.get_glucose(hours)
        meal_records    = db.get_meals(hours)
        med_records     = db.get_meds(hours)
        exercise_records= db.get_exercises(hours)

        # 血糖摘要
        if glucose_records:
            vals = [r["value"] for r in glucose_records]
            g_summary = (
                f"血糖记录共 {len(vals)} 条，"
                f"均值 {sum(vals)/len(vals):.1f} mmol/L，"
                f"最低 {min(vals):.1f}，最高 {max(vals):.1f}，"
                f"最近10条：{[round(v, 1) for v in vals[-10:]]}"
            )
        else:
            g_summary = "暂无血糖记录"

        # 饮食摘要
        if meal_records:
            total_carbs = sum(r.get("carbs_g", 0) for r in meal_records)
            last_meal   = meal_records[-1]
            m_summary = (
                f"饮食记录共 {len(meal_records)} 条，"
                f"总碳水摄入 {total_carbs:.0f} g；"
                f"最近一餐：{last_meal['food']}（{last_meal.get('carbs_g', 0)} g 碳水，"
                f"{last_meal.get('meal_type', '')}）"
            )
        else:
            m_summary = "暂无饮食记录"

        # 用药摘要
        if med_records:
            taken_cnt = sum(1 for r in med_records if r.get("taken", 1))
            drug_set  = list(dict.fromkeys(r["name"] for r in med_records))[:5]
            med_summary = (
                f"用药记录共 {len(med_records)} 条，已服 {taken_cnt} 次；"
                f"涉及药物：{', '.join(drug_set)}"
            )
        else:
            med_summary = "暂无用药记录"

        # 运动摘要
        if exercise_records:
            total_min = sum(r.get("duration_min", 0) for r in exercise_records)
            last_ex   = exercise_records[-1]
            ex_summary = (
                f"运动记录共 {len(exercise_records)} 条，总时长 {total_min} 分钟；"
                f"最近运动：{last_ex['type']} {last_ex.get('duration_min', 0)} 分钟"
                f"（{last_ex.get('intensity', '')}强度）"
            )
        else:
            ex_summary = "暂无运动记录"

        risk_level = res.get("overall_status", "UNKNOWN")
        risk_summary = res.get("summary", "")

        ai_prompt = f"""请基于以下糖尿病患者最近 {days} 天的健康数据进行综合风险评估，并预测血糖状态变化趋势。

【血糖数据】
{g_summary}

【饮食数据】
{m_summary}

【用药数据】
{med_summary}

【运动数据】
{ex_summary}

【规则引擎评估结果】
风险等级：{risk_level}
{risk_summary}

请提供以下内容（格式清晰，使用 Markdown）：

1. **综合风险评估**：结合血糖波动、饮食、运动和用药情况，评估当前健康风险等级及主要风险因素。

2. **血糖趋势预测**：预测未来 24~48 小时血糖可能的变化趋势（上升 / 稳定 / 下降），并说明依据。

3. **关键影响因素**：列出最影响血糖控制的 2~3 个关键因素。

4. **短期改善建议**：给出 2~3 条具体可行的短期建议。

请用专业、简洁的中文回答，重要决策请提示咨询主治医生。"""

        client = get_client()
        if not client:
            st.session_state["risk_ai_text"] = "⚠️ 请先在「设置」中配置 DeepSeek API Key"
        else:
            with st.spinner("🤖 AI 正在分析数据并预测趋势…"):
                try:
                    stream = client.chat.completions.create(
                        model="deepseek-chat",
                        messages=[
                            {"role": "system",
                             "content": "你是专业的内分泌科医学顾问，擅长糖尿病管理，"
                                        "回答准确专业，使用中文。"},
                            {"role": "user", "content": ai_prompt},
                        ],
                        max_tokens=900,
                        stream=True,
                    )
                    full_text = ""
                    ai_ph = st.empty()
                    for chunk in stream:
                        delta = chunk.choices[0].delta
                        if delta.content:
                            full_text += delta.content
                            ai_ph.markdown(full_text + "▌")
                    ai_ph.empty()          # 流式占位符清除，结果存入 session_state
                    st.session_state["risk_ai_text"] = full_text
                except Exception as e:
                    st.session_state["risk_ai_text"] = f"⚠️ AI 分析失败：{e}"

    # ── 展示已缓存的 AI 评估结果 ──────────────────────────────
    cached_ai = st.session_state.get("risk_ai_text")
    if cached_ai:
        st.markdown("#### 🤖 AI 综合分析与趋势预测")
        st.markdown(cached_ai)
        st.caption("⚠️ 以上分析仅供参考，重要医疗决策请咨询主治医生。")


# ══════════════════════════════════════════════════════════════
# 11. 生成报告页
# ══════════════════════════════════════════════════════════════
def page_report():
    st.markdown("## 📄 生成健康报告")
    st.caption("报告保存至本地，可下载发给主治医生或直接发送至您的QQ邮箱。")

    col_opts, col_info = st.columns([1, 1])
    with col_opts:
        days  = st.slider("报告周期（天）", 3, 30, 7)
        rname = st.text_input("报告名称（可选）",
                              placeholder=f"report_{datetime.now().strftime('%Y%m%d')}")
        if st.button("🚀 生成报告", type="primary", use_container_width=True):
            with st.spinner("正在生成报告…"):
                res = json.loads(execute_tool("generate_report", {
                    "days": days, "report_name": rname or ""
                }))
            st.success("✅ 报告生成成功！")
            txt_path  = res.get("txt_path",  "")
            html_path = res.get("html_path", "")

            ca, cb = st.columns(2)
            with ca:
                st.code(txt_path, language=None)
                if txt_path and Path(txt_path).exists():
                    st.download_button(
                        "⬇️ 下载 TXT",
                        Path(txt_path).read_text(encoding="utf-8").encode("utf-8"),
                        Path(txt_path).name, "text/plain",
                        use_container_width=True
                    )
            with cb:
                st.code(html_path, language=None)
                if html_path and Path(html_path).exists():
                    st.download_button(
                        "⬇️ 下载 HTML",
                        Path(html_path).read_text(encoding="utf-8").encode("utf-8"),
                        Path(html_path).name, "text/html",
                        use_container_width=True
                    )

            # 发送到邮箱
            if email_service.is_configured():
                if st.button("📧 发送报告到QQ邮箱", use_container_width=True):
                    with st.spinner("发送中…"):
                        ok, msg = email_service.send_report(txt_path, html_path, days)
                    if ok:
                        st.success(f"✅ {msg}")
                    else:
                        st.error(f"❌ {msg}")
            else:
                st.info("💡 在「设置」中配置QQ邮箱后，可直接发送报告到邮箱。")

            s = res.get("summary", {})
            if s:
                st.divider()
                c1, c2, c3, c4 = st.columns(4)
                c1.metric("血糖记录",   f"{s.get('glucose_readings',0)} 次")
                c2.metric("7天均值",    f"{s.get('mean_glucose',0):.1f} mmol/L")
                c3.metric("TIR",        f"{s.get('tir_percent',0):.1f}%")
                c4.metric("用药依从性", f"{s.get('medication_adherence',0):.1f}%")

    with col_info:
        st.markdown("""
**报告包含内容：**
- 📊 血糖统计（均值 / TIR / TAR / TBR）
- 📈 TIR 可视化条形图
- 💊 用药依从性分析
- 🥗 每日碳水摄入趋势图
- 🏃 运动记录汇总
- ⚕️ 医疗免责声明

**报告格式：**
- **TXT** — 纯文本，可直接打印
- **HTML** — 彩色网页，适合在线查看
""")

    st.divider()
    hdr_col, btn_col = st.columns([3, 1])
    hdr_col.markdown("**📂 历史报告**")
    txt_files  = {f.stem: f for f in REPORTS_DIR.glob("*.txt")}
    html_files = {f.stem: f for f in REPORTS_DIR.glob("*.html")}
    all_stems  = sorted(set(txt_files) | set(html_files), reverse=True)
    if all_stems:
        with btn_col:
            if st.button("🗑️ 清空全部", use_container_width=True):
                st.session_state["_confirm_clear_reports"] = True
        if st.session_state.get("_confirm_clear_reports"):
            st.warning("⚠️ 确定要删除全部历史报告？此操作不可恢复。")
            cc1, cc2 = st.columns(2)
            with cc1:
                if st.button("确认删除", type="primary", use_container_width=True):
                    for f in list(REPORTS_DIR.glob("*.txt")) + list(REPORTS_DIR.glob("*.html")):
                        f.unlink(missing_ok=True)
                    st.session_state.pop("_confirm_clear_reports", None)
                    st.success("✅ 历史报告已全部清空")
                    st.rerun()
            with cc2:
                if st.button("取消", use_container_width=True):
                    st.session_state.pop("_confirm_clear_reports", None)
                    st.rerun()
        for stem in all_stems[:10]:
            c1, c2, c3 = st.columns([4, 1, 1])
            c1.text(stem)
            with c2:
                if stem in txt_files:
                    f = txt_files[stem]
                    st.download_button("📄 TXT", f.read_bytes(), f.name,
                                       "text/plain", key=f"hl_t_{stem}")
            with c3:
                if stem in html_files:
                    f = html_files[stem]
                    st.download_button("🌐 HTML", f.read_bytes(), f.name,
                                       "text/html", key=f"hl_h_{stem}")
    else:
        st.info("暂无历史报告。")


# ══════════════════════════════════════════════════════════════
# 12. 提醒服务页
# ══════════════════════════════════════════════════════════════
_TYPE_ZH  = {"medication":"💊 用药","diet":"🥗 饮食","exercise":"🏃 运动","doctor":"🏥 就医"}
_DOW_CHAR = "一二三四五六日"


def page_reminders():
    st.markdown("## 🔔 提醒服务")
    st.caption("设置定时提醒，到点自动发送邮件到您的QQ邮箱。")

    if not email_service.is_configured():
        st.warning("⚠️ 请先在「设置」→「QQ邮箱配置」中填写授权码，"
                   "提醒邮件才能正常发送。")

    # ── 现有提醒列表 ──────────────────────────────────────────
    reminders = db.get_reminders()
    if not reminders:
        st.info("暂无提醒，请在下方添加。")
    else:
        st.markdown("### 现有提醒")
        for r in reminders:
            days_list = r["days_of_week"].split(",")
            days_str  = "、".join(
                f"周{_DOW_CHAR[int(d)-1]}"
                for d in days_list if d.strip().isdigit()
            )
            with st.container(border=True):
                hdr, col_en, col_test, col_del = st.columns([4, 1, 1, 1])
                with hdr:
                    st.markdown(
                        f"**{_TYPE_ZH.get(r['remind_type'], r['remind_type'])}** "
                        f"· {r['name']}"
                    )
                    st.caption(f"⏰ {r['hour']:02d}:{r['minute']:02d} · {days_str}")
                    if r["message"]:
                        st.caption(r["message"])
                with col_en:
                    new_en = st.toggle("启用", value=bool(r["enabled"]),
                                       key=f"re_{r['id']}")
                    if new_en != bool(r["enabled"]):
                        db.update_reminder(r["id"], enabled=1 if new_en else 0)
                        st.rerun()
                with col_test:
                    if st.button("🧪 测试", key=f"rt_{r['id']}",
                                 use_container_width=True):
                        ok, msg = email_service.send_reminder(
                            r["name"], r["message"] or f"这是【{r['name']}】的测试提醒邮件。"
                        )
                        if ok:  st.toast(f"✅ {msg}")
                        else:   st.toast(f"❌ {msg}")
                with col_del:
                    if st.button("🗑️ 删除", key=f"rd_{r['id']}",
                                 use_container_width=True):
                        db.delete_reminder(r["id"])
                        st.rerun()

    st.divider()

    # ── 添加新提醒 ────────────────────────────────────────────
    st.markdown("### ➕ 添加新提醒")
    with st.form("add_reminder", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            name = st.text_input("提醒名称 *", placeholder="如：早晨服药")
            remind_type = st.selectbox(
                "类型",
                list(_TYPE_ZH.keys()),
                format_func=lambda x: _TYPE_ZH[x]
            )
            message = st.text_area(
                "提醒内容（邮件正文）",
                placeholder="如：记得服用二甲双胍500mg，饭后服用。",
                height=80
            )
        with c2:
            hour   = st.number_input("时（0–23）", 0, 23, 8)
            minute = st.number_input("分（0–59）", 0, 59, 0, step=5)
            days   = st.multiselect(
                "提醒星期",
                ["1","2","3","4","5","6","7"],
                default=["1","2","3","4","5","6","7"],
                format_func=lambda x: f"周{_DOW_CHAR[int(x)-1]}"
            )

        if st.form_submit_button("➕ 添加提醒", type="primary",
                                 use_container_width=True):
            if not name.strip():
                st.error("请填写提醒名称")
            elif not days:
                st.error("请至少选择一天")
            else:
                db.insert_reminder(
                    name=name.strip(),
                    remind_type=remind_type,
                    hour=int(hour),
                    minute=int(minute),
                    days_of_week=",".join(sorted(days)),
                    message=message.strip(),
                )
                st.success(f"✅ 已添加提醒：{name}")
                st.rerun()

    st.divider()
    st.info("""
**📝 提醒服务说明**

- 应用运行时，后台每分钟自动检查是否有到期提醒
- 到达设定时间且匹配星期时，自动发送邮件到您的QQ邮箱
- 点击「🧪 测试」可立即发送测试邮件，验证邮箱配置是否正确
- 需要在「设置」中配置QQ邮箱授权码才能发送
- **注意：** 关闭浏览器标签页但保持应用进程运行，提醒仍会工作
""")


# ══════════════════════════════════════════════════════════════
# 13. 就医指南页
# ══════════════════════════════════════════════════════════════
def page_medical_guide():
    st.markdown("## 🏥 就医指南")
    st.caption("根据您的地址搜索附近医院，并结合健康记录智能推荐就医方案。")

    client = get_client()
    if not client:
        st.error("⚙️ 请先在「设置」中配置 DeepSeek API Key")
        return

    col_l, col_r = st.columns(2)

    # ── 左列：附近医院搜索 ─────────────────────────────────────
    with col_l:
        st.markdown("### 🔍 附近医院搜索")
        address = st.text_input(
            "所在地址",
            value=st.session_state.get("patient_address", ""),
            placeholder="例如：北京市朝阳区建国路",
            help="可在「个人档案」中预填住址，搜索时自动使用"
        )
        dept = st.text_input(
            "科室需求（可选）",
            value="内分泌科",
            placeholder="例如：内分泌科、糖尿病科"
        )

        if st.button("🔍 搜索附近医院", type="primary", use_container_width=True):
            if not address.strip():
                st.warning("请填写您的地址，或先到「个人档案」中保存住址。")
            else:
                prompt = f"""请推荐位于"{address}"附近的知名医院信息，
重点关注开设{dept or '内分泌科/糖尿病科'}的医院。
请以 Markdown 格式输出，包含以下内容：
1. 医院名称
2. 医院等级（三甲/二甲等）
3. 大致方位或地址
4. {dept or '内分泌科'}就诊相关信息
5. 普通门诊参考时间（如：周一至周五上午）

推荐 3~5 家，优先三甲医院。
最后请注明：具体门诊时间和挂号方式请致电医院或官网确认。"""
                with st.spinner("AI 正在搜索附近医院信息…"):
                    try:
                        stream = client.chat.completions.create(
                            model="deepseek-chat",
                            messages=[
                                {"role": "system",
                                 "content": "你是熟悉中国各地医院情况的医疗信息助手，"
                                            "回答准确、有条理，使用中文。"},
                                {"role": "user", "content": prompt},
                            ],
                            max_tokens=900, stream=True,
                        )
                        full = ""
                        ph = st.empty()
                        for chunk in stream:
                            d = chunk.choices[0].delta
                            if d.content:
                                full += d.content
                                ph.markdown(full + "▌")
                        ph.markdown(full)
                        st.session_state["hospital_search_result"] = full
                        st.caption("⚠️ 以上信息基于 AI 知识库，就诊前请致电医院确认最新安排。")
                    except Exception as e:
                        st.error(f"搜索失败：{e}")

        # 展示缓存结果
        elif st.session_state.get("hospital_search_result"):
            st.markdown(st.session_state["hospital_search_result"])
            st.caption("⚠️ 以上信息基于 AI 知识库，就诊前请致电确认。")

    # ── 右列：AI 就医推荐 ──────────────────────────────────────
    with col_r:
        st.markdown("### 🤖 AI 智能就医推荐")
        st.caption("根据您的健康档案和近期数据，AI 生成个性化就医建议。")

        days_med = st.slider("参考近期数据（天）", 3, 30, 7, key="med_guide_days")

        if st.button("🤖 生成就医推荐方案", type="primary", use_container_width=True):
            # 收集患者信息
            name    = st.session_state.get("patient_name", "患者")
            age     = st.session_state.get("patient_age", "未知")
            gender  = st.session_state.get("user_gender", "未知")
            height  = st.session_state.get("user_height", "未知")
            weight  = st.session_state.get("user_weight", "未知")
            addr    = st.session_state.get("patient_address", "未填写")
            history = st.session_state.get("patient_medical_history", "无")
            allergy = st.session_state.get("patient_allergies", "无")

            # 收集健康数据
            hours = days_med * 24
            glucose_recs  = db.get_glucose(hours)
            meal_recs     = db.get_meals(hours)
            med_recs      = db.get_meds(hours)
            exercise_recs = db.get_exercises(hours)
            visit_recs    = db.get_visits(5)

            g_txt = "暂无"
            if glucose_recs:
                vals = [r["value"] for r in glucose_recs]
                g_txt = (f"共{len(vals)}条，均值{sum(vals)/len(vals):.1f} mmol/L，"
                         f"最低{min(vals):.1f}，最高{max(vals):.1f}，"
                         f"最近5条：{[round(v,1) for v in vals[-5:]]}")

            meal_txt = f"共{len(meal_recs)}条" if meal_recs else "暂无"
            med_txt  = (f"共{len(med_recs)}条，药物：{', '.join(set(r['name'] for r in med_recs[:5]))}"
                        if med_recs else "暂无")
            ex_txt   = (f"共{len(exercise_recs)}条，总{sum(r.get('duration_min',0) for r in exercise_recs)}分钟"
                        if exercise_recs else "暂无")

            last_visit_txt = "暂无就诊记录"
            if visit_recs:
                v = visit_recs[0]
                last_visit_txt = (f"{v['ts'][:10]} 于 {v['hospital']}"
                                  f"（{v.get('department','')}），诊断：{v.get('diagnosis','未记录')}，"
                                  f"医嘱：{v.get('prescription','未记录')}")

            rec_prompt = f"""请为以下糖尿病患者生成个性化就医推荐方案：

【患者基本信息】
姓名：{name}，年龄：{age}岁，性别：{gender}，身高：{height}cm，体重：{weight}kg
住址：{addr}
既往病史：{history}
过敏史：{allergy}

【近{days_med}天健康数据摘要】
血糖：{g_txt}
饮食：{meal_txt}
用药：{med_txt}
运动：{ex_txt}
最近就诊：{last_visit_txt}

请提供（Markdown格式）：

1. **当前健康状况评估**：基于以上数据，简要评估血糖控制情况和主要风险

2. **建议就诊科室和优先级**：说明应优先就诊哪个科室，以及就诊紧迫程度（常规/较快/尽快）

3. **推荐医院方向**：根据患者住址，推荐就医方向（如当地三甲医院内分泌科），并说明挂号建议

4. **就诊前准备**：
   - 需要携带的检查报告/记录
   - 需要监测并记录的数据
   - 建议提前准备的问题清单（3~5条）

5. **就医时机建议**：在什么情况下需要立即就医或拨打120

请用专业简洁的中文回答，重要事项加粗标注。"""

            with st.spinner("🤖 AI 正在生成就医推荐方案…"):
                try:
                    stream = client.chat.completions.create(
                        model="deepseek-chat",
                        messages=[
                            {"role": "system",
                             "content": "你是专业的内分泌科医学顾问，擅长糖尿病管理和就医指导，"
                                        "回答准确、有条理，使用中文。"},
                            {"role": "user", "content": rec_prompt},
                        ],
                        max_tokens=1000, stream=True,
                    )
                    full = ""
                    ph2 = st.empty()
                    for chunk in stream:
                        d = chunk.choices[0].delta
                        if d.content:
                            full += d.content
                            ph2.markdown(full + "▌")
                    ph2.markdown(full)
                    st.session_state["medical_rec_result"] = full
                    st.caption("⚠️ 以上建议仅供参考，不构成医疗诊断，请遵医嘱。")
                except Exception as e:
                    st.error(f"生成失败：{e}")

        elif st.session_state.get("medical_rec_result"):
            st.markdown(st.session_state["medical_rec_result"])
            st.caption("⚠️ 以上建议仅供参考，不构成医疗诊断，请遵医嘱。")

    # ── 底部：常用急救电话 ─────────────────────────────────────
    st.divider()
    ca, cb, cc, cd = st.columns(4)
    ca.metric("急救",   "☎️ 120")
    cb.metric("健康热线", "☎️ 12320")
    cc.metric("心理援助", "☎️ 12345")
    cd.metric("投诉举报", "☎️ 12320")


# ══════════════════════════════════════════════════════════════
# 15. 个人档案页
# ══════════════════════════════════════════════════════════════
def page_profile():
    st.markdown("## 👤 个人档案")
    st.caption("完善您的基本信息，AI分析、就医推荐、卡路里估算等功能将自动使用这些数据。")

    cfg = email_service.load_config()
    saved_profile = cfg.get("profile", {})

    _pf_n = st.session_state.get("_pf_reset_n", 0)
    with st.form(f"profile_form_{_pf_n}"):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input(
                "姓名",
                value=st.session_state.get("patient_name", ""),
                placeholder="例如：张三"
            )
            age = st.number_input(
                "年龄",
                min_value=1, max_value=120,
                value=int(st.session_state.get("patient_age", 30))
            )
            gender = st.selectbox(
                "性别",
                ["男", "女", "其他"],
                index=["男", "女", "其他"].index(
                    st.session_state.get("user_gender", "男")
                )
            )
            height = st.number_input(
                "身高（cm）",
                min_value=100, max_value=250,
                value=int(st.session_state.get("user_height", 170))
            )
            weight = st.number_input(
                "体重（kg）",
                min_value=30, max_value=300,
                value=int(st.session_state.get("user_weight", 65))
            )

        with col2:
            address = st.text_area(
                "住址（用于就医指南搜索医院）",
                value=st.session_state.get("patient_address", ""),
                height=80,
                placeholder="例如：北京市朝阳区建国路93号"
            )
            medical_history = st.text_area(
                "既往病史",
                value=st.session_state.get("patient_medical_history", ""),
                height=90,
                placeholder="例如：高血压10年，冠心病，2型糖尿病5年"
            )
            allergies = st.text_area(
                "过敏史",
                value=st.session_state.get("patient_allergies", ""),
                height=70,
                placeholder="例如：青霉素过敏；无已知过敏"
            )

        col_save_p, col_reset_p = st.columns(2)
        with col_save_p:
            saved = st.form_submit_button("💾 保存个人档案", type="primary",
                                          use_container_width=True)
        with col_reset_p:
            reset_profile = st.form_submit_button("🗑️ 重置档案", use_container_width=True)

    if reset_profile:
        profile_keys = [
            "patient_name", "patient_age", "user_gender", "user_height",
            "user_weight", "patient_address", "patient_medical_history",
            "patient_allergies", "_profile_loaded",
        ]
        for k in profile_keys:
            st.session_state.pop(k, None)
        cfg.pop("profile", None)
        email_service.save_config(cfg)
        st.session_state["_pf_reset_n"] = _pf_n + 1
        st.success("✅ 个人档案已重置")
        st.rerun()

    if saved:
        # 更新 session state
        st.session_state["patient_name"]             = name
        st.session_state["patient_age"]              = int(age)
        st.session_state["user_gender"]              = gender
        st.session_state["user_height"]              = int(height)
        st.session_state["user_weight"]              = int(weight)
        st.session_state["patient_address"]          = address
        st.session_state["patient_medical_history"]  = medical_history
        st.session_state["patient_allergies"]        = allergies

        # 持久化到 config.json
        cfg["profile"] = {
            "patient_name":    name,
            "patient_age":     int(age),
            "user_gender":     gender,
            "user_height":     int(height),
            "user_weight":     int(weight),
            "patient_address": address,
            "patient_medical_history": medical_history,
            "patient_allergies": allergies,
        }
        email_service.save_config(cfg)
        st.success("✅ 个人档案已保存，下次启动自动加载。")

    # ── 当前 BMI 展示 ──────────────────────────────────────────
    h = st.session_state.get("user_height", 170)
    w = st.session_state.get("user_weight", 65)
    if h and w:
        bmi = w / ((h / 100) ** 2)
        label = ("偏轻" if bmi < 18.5 else
                 "正常" if bmi < 24 else
                 "超重" if bmi < 28 else "肥胖")
        c1, c2, c3 = st.columns(3)
        c1.metric("BMI", f"{bmi:.1f}", label)
        c2.metric("身高", f"{h} cm")
        c3.metric("体重", f"{w} kg")


# ══════════════════════════════════════════════════════════════
# 16. 数据管理页
# ══════════════════════════════════════════════════════════════

# 列名中文映射（用于编辑表格的表头显示）
_COL_RENAME = {
    "glucose":   {
        "id": "ID", "ts": "记录时间", "value": "血糖值(mmol/L)",
        "type": "类型", "meal_offset_min": "餐前/后(分钟)", "notes": "备注",
    },
    "meals":     {
        "id": "ID", "ts": "记录时间", "food": "食物",
        "carbs_g": "碳水(g)", "meal_type": "餐次", "gi": "GI分级", "notes": "备注",
    },
    "meds":      {
        "id": "ID", "ts": "记录时间", "name": "药物名称",
        "dose": "剂量", "taken": "按时服药", "notes": "备注",
    },
    "exercises": {
        "id": "ID", "ts": "记录时间", "type": "运动类型",
        "duration_min": "时长(分钟)", "intensity": "强度", "notes": "备注",
    },
    "visits":    {
        "id": "ID", "ts": "就诊时间", "hospital": "医院", "department": "科室",
        "doctor": "医生", "diagnosis": "诊断", "prescription": "医嘱", "notes": "备注",
    },
}

# 枚举值中文映射（按原始列名）
_COL_VAL_TO_ZH = {
    "type":      {"fasting": "空腹", "pre_meal": "餐前", "post_meal": "餐后",
                  "bedtime": "睡前", "random": "随机"},
    "meal_type": {"breakfast": "早餐", "lunch": "午餐", "dinner": "晚餐", "snack": "加餐"},
    "gi":        {"low": "低GI", "medium": "中GI", "high": "高GI"},
    "intensity": {"low": "低强度", "moderate": "中等强度", "high": "高强度"},
}

_TABLE_META = {
    "glucose":   {"label": "血糖记录",  "icon": "📊"},
    "meals":     {"label": "饮食记录",  "icon": "🥗"},
    "meds":      {"label": "用药记录",  "icon": "💊"},
    "exercises": {"label": "运动记录",  "icon": "🏃"},
    "visits":    {"label": "就诊记录",  "icon": "🏥"},
}


def page_data_management():
    st.markdown("## 📂 数据管理")
    st.caption("清空历史数据或直接编辑已有记录。所有操作不可撤销，请谨慎操作。")

    # ── 存储位置信息 ──────────────────────────────────────────
    with st.expander("📁 数据存储位置", expanded=False):
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**数据库文件**")
            st.code(str(db.DB_PATH), language=None)
        with c2:
            st.markdown("**报告目录**")
            st.code(str(REPORTS_DIR), language=None)

    st.divider()
    tab_clear, tab_edit = st.tabs(["🗑️ 清空数据", "✏️ 编辑记录"])

    # ── 清空数据 ─────────────────────────────────────────────
    with tab_clear:
        st.warning("⚠️ 清空后数据无法恢复，请确认后操作。")

        st.markdown("#### 按类别清空")
        for tbl, meta in _TABLE_META.items():
            count = len(db.get_all_records(tbl))
            col_info, col_btn = st.columns([4, 1])
            with col_info:
                st.markdown(f"{meta['icon']} **{meta['label']}** — 共 {count} 条")
            with col_btn:
                if st.button(f"清空", key=f"clr_{tbl}", type="secondary",
                             use_container_width=True, disabled=(count == 0)):
                    n = db.clear_table(tbl)
                    st.toast(f"✅ 已清空 {meta['label']}（{n} 条）")
                    st.rerun()

        st.divider()
        st.markdown("#### 清空全部数据")
        st.error("以下操作将删除**所有**健康数据，包括血糖、饮食、用药、运动和就诊记录。")
        confirm = st.checkbox("我确认要清空全部数据，此操作不可恢复", key="confirm_clear_all")
        if st.button("🗑️ 清空全部数据", type="primary", disabled=not confirm):
            total = 0
            for tbl in _TABLE_META:
                total += db.clear_table(tbl)
            st.success(f"✅ 已清空全部数据（共 {total} 条）")
            st.rerun()

    # ── 编辑记录 ─────────────────────────────────────────────
    with tab_edit:
        st.caption("选择数据类别，可直接在表格中修改数值，完成后点击「保存修改」。")
        tbl_options = {f"{m['icon']} {m['label']}": k for k, m in _TABLE_META.items()}
        choice = st.selectbox("选择数据类别", list(tbl_options.keys()))
        tbl_name = tbl_options[choice]

        records = db.get_all_records(tbl_name)
        if not records:
            st.info("暂无数据")
        else:
            try:
                import pandas as pd
                df = pd.DataFrame(records)

                # ── 1. 翻译枚举值为中文 ──────────────────────
                df_display = df.copy()
                for col, val_map in _COL_VAL_TO_ZH.items():
                    if col in df_display.columns:
                        df_display[col] = df_display[col].map(
                            lambda x, vm=val_map: vm.get(x, x)
                        )

                # ── 2. 翻译列名为中文 ────────────────────────
                rename_map   = _COL_RENAME.get(tbl_name, {})
                reverse_rename = {v: k for k, v in rename_map.items()}
                df_display = df_display.rename(columns=rename_map)

                # ── 3. 构建 column_config（使用中文列名作为 key）──
                col_cfg = {
                    rename_map.get("id", "id"):
                        st.column_config.NumberColumn("ID", disabled=True)
                }
                for orig_col, val_map in _COL_VAL_TO_ZH.items():
                    zh_col = rename_map.get(orig_col, orig_col)
                    if zh_col in df_display.columns:
                        col_cfg[zh_col] = st.column_config.SelectboxColumn(
                            zh_col,
                            options=list(val_map.values()),
                            required=True,
                        )
                if tbl_name == "meds":
                    zh_taken = rename_map.get("taken", "taken")
                    col_cfg[zh_taken] = st.column_config.CheckboxColumn(
                        zh_taken, help="勾选=已按时服用，取消=漏服", default=True
                    )

                zh_id = rename_map.get("id", "id")
                edited_df = st.data_editor(
                    df_display,
                    use_container_width=True,
                    num_rows="fixed",
                    disabled=[zh_id],
                    column_config=col_cfg,
                    key=f"editor_{tbl_name}",
                )

                if st.button("💾 保存修改", type="primary", use_container_width=True):
                    result_df = edited_df.copy()
                    # 反向翻译枚举值回英文
                    for orig_col, val_map in _COL_VAL_TO_ZH.items():
                        zh_col = rename_map.get(orig_col, orig_col)
                        if zh_col in result_df.columns:
                            rev = {v: k for k, v in val_map.items()}
                            result_df[zh_col] = result_df[zh_col].map(
                                lambda x, rm=rev: rm.get(x, x)
                            )
                    # 反向翻译列名回英文
                    result_df = result_df.rename(columns=reverse_rename)
                    edited_records = result_df.to_dict(orient="records")
                    try:
                        db.replace_table_records(tbl_name, edited_records)
                        st.success(f"✅ 已保存 {len(edited_records)} 条记录")
                        st.rerun()
                    except Exception as e:
                        st.error(f"保存失败：{e}")
            except ImportError:
                st.error("需要安装 pandas：pip install pandas")


# ══════════════════════════════════════════════════════════════
# 17. 设置页
# ══════════════════════════════════════════════════════════════

def _create_desktop_shortcut() -> None:
    """在 Windows 桌面创建「糖小智」快捷方式，使用 pythonw.exe 静默启动。
    使用 -EncodedCommand 传递脚本，彻底避免编码和引号转义问题。
    """
    import base64

    app_dir  = Path(__file__).parent
    launcher = app_dir / "启动糖小智.pyw"

    if not launcher.exists():
        st.error("❌ 未找到 启动糖小智.pyw，请确保该文件在应用目录中")
        return

    # pythonw.exe（无控制台窗口版 Python）
    pythonw = Path(sys.executable).parent / "pythonw.exe"
    if not pythonw.exists():
        pythonw = Path(sys.executable)

    # 桌面路径（中英文系统兼容）
    desktop = Path.home() / "Desktop"
    if not desktop.exists():
        desktop = Path.home() / "桌面"
    if not desktop.exists():
        st.error("❌ 找不到桌面目录，请手动创建快捷方式")
        return

    lnk_path = desktop / "糖小智.lnk"

    # ── 构造 PowerShell 脚本 ────────────────────────────────
    # Arguments 字段需要把 launcher 路径用双引号包起来（防空格），
    # 在 PS 里用单引号括住整个值：$s.Arguments = '"路径"'
    launcher_arg = f'"{launcher}"'   # 路径两端加双引号（PS单引号字符串内的内容）
    ps_lines = [
        "$ws = New-Object -ComObject WScript.Shell",
        f"$s = $ws.CreateShortcut('{lnk_path}')",
        f"$s.TargetPath = '{pythonw}'",
        f"$s.Arguments = '{launcher_arg}'",
        f"$s.WorkingDirectory = '{app_dir}'",
        "$s.Description = 'TangXiaoZhi Diabetes Assistant'",
        "$s.Save()",
    ]
    ps_code = "\r\n".join(ps_lines)

    # PowerShell -EncodedCommand 需要 UTF-16LE + Base64
    encoded = base64.b64encode(ps_code.encode("utf-16-le")).decode("ascii")

    try:
        result = subprocess.run(
            ["powershell", "-NoProfile", "-NonInteractive",
             "-EncodedCommand", encoded],
            capture_output=True, text=True, timeout=15,
        )
        if lnk_path.exists():
            st.success(
                "✅ 桌面快捷方式已创建：**糖小智.lnk**\n\n"
                "双击即可静默启动（无终端窗口）。"
                "关闭所有浏览器标签页后进程将自动退出。"
            )
        else:
            err = (result.stderr.strip() or result.stdout.strip() or "未知错误")
            st.error(f"❌ 创建失败：{err}")
    except Exception as e:
        st.error(f"❌ 创建失败：{e}")


def page_settings():
    st.markdown("## ⚙️ 设置")

    # ── DeepSeek API ──────────────────────────────────────────
    st.markdown("### DeepSeek API 配置")
    cur = st.session_state.api_key or os.environ.get("DEEPSEEK_API_KEY", "")
    if cur:
        st.success(f"✅ API Key 已配置：`{cur[:8]}…{cur[-4:]}`")
    else:
        st.error("❌ 未配置 API Key，AI 对话功能不可用。")

    new_key = st.text_input("输入 DeepSeek API Key", type="password",
                            placeholder="sk-…",
                            help="前往 platform.deepseek.com 获取")
    col_save_key, col_reset_key = st.columns(2)
    with col_save_key:
        if st.button("💾 保存 API Key", type="primary", use_container_width=True):
            if new_key.startswith("sk-"):
                st.session_state.api_key = new_key
                st.success("✅ 已保存（本次会话有效）。"
                           "也可设置环境变量 DEEPSEEK_API_KEY 永久生效。")
            else:
                st.error("❌ Key 格式不对，应以 sk- 开头")
    with col_reset_key:
        if st.button("🗑️ 清除 API Key", use_container_width=True):
            st.session_state.api_key = ""
            st.rerun()

    st.divider()

    # ── 模型选择 ──────────────────────────────────────────────
    st.markdown("### 模型选择")
    cur_model = st.session_state.get("ds_model", "deepseek-chat")
    model = st.radio(
        "选择模型",
        ["deepseek-chat", "deepseek-reasoner"],
        index=0 if cur_model == "deepseek-chat" else 1,
        horizontal=True,
        help="deepseek-chat = V3（日常推荐）  deepseek-reasoner = R1（深度推理，适合复杂分析）",
    )
    if model != cur_model:
        st.session_state.ds_model    = model
        st.session_state.api_messages = []
        st.session_state.chat_display = []
        st.success(f"已切换到 {model}，对话历史已清空。")

    st.info("""
**两个模型区别：**
- **deepseek-chat (V3)** ✅ 日常推荐 — 响应速度快，价格低，适合日常对话、数据记录和快速问答
- **deepseek-reasoner (R1)** — 具备深度思维链推理能力，回答前会先进行深度思考（可在对话中看到推理过程），适合复杂医疗分析、趋势预测等需要深度推理的场景，响应较慢、价格较高
""")

    st.divider()

    # ── QQ 邮箱配置 ───────────────────────────────────────────
    st.markdown("### 📧 QQ 邮箱配置")
    st.caption("用于接收提醒通知和健康报告。使用QQ邮箱授权码（非登录密码）。")

    cfg = email_service.load_config()
    if email_service.is_configured():
        st.success(f"✅ 邮箱已配置：{cfg.get('from_addr','')} → {cfg.get('to_addr','')}")

    with st.form("email_config"):
        from_addr = st.text_input(
            "发件 QQ 邮箱",
            value=cfg.get("from_addr", ""),
            placeholder="123456789@qq.com"
        )
        auth_code = st.text_input(
            "QQ 邮箱授权码",
            value=cfg.get("auth_code", ""),
            type="password",
            placeholder="在 QQ 邮箱「设置→账户→SMTP」中生成"
        )
        to_addr = st.text_input(
            "接收邮箱（可与发件相同）",
            value=cfg.get("to_addr", ""),
            placeholder="me@example.com"
        )
        col_save, col_test, col_reset_email = st.columns(3)
        with col_save:
            saved  = st.form_submit_button("💾 保存配置", use_container_width=True,
                                           type="primary")
        with col_test:
            tested = st.form_submit_button("🧪 发送测试邮件", use_container_width=True)
        with col_reset_email:
            reset_email = st.form_submit_button("🗑️ 清除配置", use_container_width=True)

    if saved or tested:
        email_service.save_config({
            "from_addr": from_addr.strip(),
            "auth_code": auth_code.strip(),
            "to_addr":   to_addr.strip(),
        })
        if saved:
            st.success("✅ 邮箱配置已保存")
        if tested:
            with st.spinner("发送测试邮件…"):
                ok, msg = email_service.send_email(
                    "糖小智测试邮件",
                    "您好！这封邮件说明您的QQ邮箱配置已成功，糖小智可以正常发送提醒和报告。"
                )
            if ok:  st.success(f"✅ {msg}")
            else:   st.error(f"❌ {msg}")
    if reset_email:
        existing = email_service.load_config()
        reset_cfg = {"from_addr": "", "auth_code": "", "to_addr": ""}
        if "profile" in existing:
            reset_cfg["profile"] = existing["profile"]
        email_service.save_config(reset_cfg)
        st.success("✅ 邮箱配置已清除")
        st.rerun()

    with st.expander("📖 如何获取 QQ 邮箱授权码"):
        st.markdown("""
1. 登录 [mail.qq.com](https://mail.qq.com)
2. 点击右上角「设置」→「账户」
3. 找到「POP3/IMAP/SMTP/Exchange/CardDAV/CalDAV 服务」
4. 开启 **「SMTP 服务」**，按提示发送短信验证
5. 复制生成的 **16位授权码** 粘贴到上方（注意：不是 QQ 密码）
""")

    st.divider()

    # ── 快捷启动 ──────────────────────────────────────────────
    st.markdown("### 🖥️ 快捷启动")
    st.caption(
        "在桌面创建「糖小智」快捷方式，双击即可静默启动（无终端窗口）。"
        "关闭所有浏览器标签页后，后台进程会自动退出。"
    )
    if st.button("🖥️ 创建桌面快捷方式", use_container_width=True, type="primary"):
        _create_desktop_shortcut()

    st.divider()
    st.markdown("""
### 关于

**糖小智 v1.2** — 基于 DeepSeek V3 / R1 构建

- 🔒 数据 100% 本地存储，不上传云端
- 🤖 AI 由 DeepSeek 驱动（需自行提供 API Key）
- 📧 提醒通过 QQ 邮箱 SMTP 发送（需自行配置）
- 🖥️ 通过桌面快捷方式启动可隐藏终端窗口
- ⚕️ 本应用提供的所有内容仅供参考，不构成医疗诊断或治疗建议
- 🆘 重要医疗决策请咨询主治医生
""")


# ══════════════════════════════════════════════════════════════
# 15. 侧边栏 + 路由
# ══════════════════════════════════════════════════════════════
PAGES = [
    "🏠 主页", "📋 记录中心", "💬 AI 对话", "📊 数据分析", "📄 生成报告",
    "🔔 提醒服务", "🏥 就医指南", "👤 个人档案", "📂 数据管理", "⚙️ 设置",
]


def main():
    # ── 顶部导航 ─────────────────────────────────────────────
    cur_page = st.session_state.get("page", PAGES[0])
    st.markdown("### 🗂️ 切换功能模块")
    top_sel  = st.selectbox(
        "切换功能模块",
        PAGES,
        index=PAGES.index(cur_page) if cur_page in PAGES else 0,
        label_visibility="collapsed",
        key="top_nav_select",
    )
    if top_sel != cur_page:
        st.session_state["page"] = top_sel
        st.rerun()

    st.divider()

    # ── 路由 ─────────────────────────────────────────────────
    page = st.session_state.get("page", PAGES[0])
    if   "记录中心" in page: page_records()
    elif "主页"    in page: page_home()
    elif "AI 对话" in page: page_chat()
    elif "数据分析" in page: page_analysis()
    elif "生成报告" in page: page_report()
    elif "提醒服务" in page: page_reminders()
    elif "就医指南" in page: page_medical_guide()
    elif "个人档案" in page: page_profile()
    elif "数据管理" in page: page_data_management()
    elif "设置"    in page: page_settings()


if __name__ == "__main__":
    main()
