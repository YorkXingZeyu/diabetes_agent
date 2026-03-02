"""email_service.py — QQ 邮箱 SMTP 服务
使用 QQ 邮箱授权码（非登录密码）发送邮件。
"""

import json
import smtplib
from email.header import Header
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import formataddr
from pathlib import Path

CONFIG_PATH = Path.home() / ".diabetes_agent" / "config.json"
SMTP_HOST   = "smtp.qq.com"
SMTP_PORT   = 465  # SSL


# ── 配置读写 ───────────────────────────────────────────────────────────────────

def load_config() -> dict:
    if CONFIG_PATH.exists():
        try:
            return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}


def save_config(cfg: dict):
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    CONFIG_PATH.write_text(
        json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def is_configured() -> bool:
    cfg = load_config()
    return bool(cfg.get("from_addr") and cfg.get("auth_code") and cfg.get("to_addr"))


# ── 核心发送 ───────────────────────────────────────────────────────────────────

def send_email(subject: str, body: str, html: str = None) -> tuple[bool, str]:
    """
    发送邮件。
    Returns: (success: bool, message: str)
    """
    cfg = load_config()
    from_addr = cfg.get("from_addr", "")
    auth_code = cfg.get("auth_code", "")
    to_addr   = cfg.get("to_addr", "")

    if not (from_addr and auth_code and to_addr):
        return False, "邮件配置不完整，请先在「设置」中配置QQ邮箱"

    msg = MIMEMultipart("alternative")
    msg["Subject"] = Header(subject, "utf-8").encode()
    msg["From"]    = formataddr((str(Header("糖小智", "utf-8")), from_addr))
    msg["To"]      = to_addr

    msg.attach(MIMEText(body, "plain", "utf-8"))
    if html:
        msg.attach(MIMEText(html, "html", "utf-8"))

    try:
        with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, timeout=15) as smtp:
            smtp.login(from_addr, auth_code)
            smtp.sendmail(from_addr, [to_addr], msg.as_string())
        return True, f"邮件已发送至 {to_addr}"
    except smtplib.SMTPAuthenticationError:
        return False, "认证失败：请检查QQ邮箱授权码是否正确"
    except smtplib.SMTPException as e:
        return False, f"SMTP 错误：{e}"
    except Exception as e:
        return False, f"发送失败：{e}"


# ── 业务快捷函数 ───────────────────────────────────────────────────────────────

def send_report(txt_path: str, html_path: str, days: int) -> tuple[bool, str]:
    """将已生成的健康报告发送到邮箱"""
    subject = f"糖小智 · 最近 {days} 天健康报告"
    body = html = None

    try:
        if txt_path and Path(txt_path).exists():
            body = Path(txt_path).read_text(encoding="utf-8")
        if html_path and Path(html_path).exists():
            html = Path(html_path).read_text(encoding="utf-8")
    except Exception as e:
        return False, f"读取报告文件失败：{e}"

    if not body and not html:
        return False, "报告文件不存在，请先生成报告"

    return send_email(subject, body or "请查看 HTML 版本报告。", html)


def send_reminder(name: str, message: str) -> tuple[bool, str]:
    """发送提醒邮件"""
    subject = f"糖小智提醒 · {name}"
    body = f"""您好！糖小智友情提醒：

【{name}】
{message}

---
此邮件由糖小智自动发送，请及时处理。
如需调整，请在糖小智「提醒服务」页面设置。
"""
    return send_email(subject, body)
