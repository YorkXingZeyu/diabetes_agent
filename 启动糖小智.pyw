"""
启动糖小智.pyw — 糖小智隐藏启动器
使用 pythonw.exe 运行，无控制台窗口。
· 自动安装/更新 Python 依赖
· 自动释放端口、启动 Streamlit
· 浏览器自动打开；关闭所有标签页后进程自动退出
"""

import subprocess
import sys
import time
import webbrowser
import urllib.request
from pathlib import Path

PORT    = 8501
URL     = f"http://localhost:{PORT}"
APP_DIR = Path(__file__).parent
APP_PY  = APP_DIR / "app.py"

CREATE_NO_WINDOW = 0x08000000   # Windows：不弹出控制台窗口


def _python_exe() -> str:
    """返回 python.exe 路径（从 pythonw.exe 所在目录推导）。"""
    candidate = Path(sys.executable).parent / "python.exe"
    return str(candidate) if candidate.exists() else sys.executable


def _install_deps() -> None:
    """静默安装 requirements.txt 中的依赖（首次或更新时自动执行）。"""
    req = APP_DIR / "requirements.txt"
    if not req.exists():
        return
    try:
        subprocess.run(
            [_python_exe(), "-m", "pip", "install",
             "-r", str(req), "--quiet", "--disable-pip-version-check"],
            cwd=str(APP_DIR),
            capture_output=True,
            creationflags=CREATE_NO_WINDOW,
            timeout=300,        # 最长等待 5 分钟
        )
    except Exception:
        pass                    # 安装失败不阻止启动（依赖已存在时直接跳过）


def _kill_port(port: int) -> None:
    """释放占用指定端口的进程。"""
    try:
        result = subprocess.run(
            f'netstat -aon | findstr ":{port} "',
            shell=True, capture_output=True, text=True,
            creationflags=CREATE_NO_WINDOW,
        )
        for line in result.stdout.splitlines():
            if "LISTENING" in line:
                pid = line.split()[-1]
                subprocess.run(
                    ["taskkill", "/PID", pid, "/F"],
                    capture_output=True, creationflags=CREATE_NO_WINDOW,
                )
    except Exception:
        pass


def _wait_ready(url: str, timeout: int = 40) -> bool:
    """轮询等待 Streamlit 就绪。"""
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url + "/_stcore/health", timeout=2):
                return True
        except Exception:
            time.sleep(0.5)
    return False


def main() -> None:
    # 1. 自动安装依赖
    _install_deps()

    # 2. 释放端口
    _kill_port(PORT)
    time.sleep(0.5)

    # 3. 启动 Streamlit（无窗口、静默）
    python_exe = _python_exe()
    cmd = [
        python_exe, "-m", "streamlit", "run", str(APP_PY),
        "--server.port",              str(PORT),
        "--browser.gatherUsageStats", "false",
        "--server.headless",          "true",
        "--theme.base",               "light",
        "--theme.primaryColor",       "#1E88E5",
        "--theme.backgroundColor",    "#f0f4f8",
        "--theme.secondaryBackgroundColor", "#ffffff",
    ]
    proc = subprocess.Popen(
        cmd,
        cwd=str(APP_DIR),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        creationflags=CREATE_NO_WINDOW,
    )

    # 4. 等待就绪后打开浏览器
    if _wait_ready(URL, timeout=40):
        webbrowser.open(URL)
    elif proc.poll() is None:   # 超时但进程仍在，仍尝试打开
        webbrowser.open(URL)

    # 5. 等待子进程结束（app.py 内置会话监控，浏览器全关后自动退出）
    proc.wait()


if __name__ == "__main__":
    main()
