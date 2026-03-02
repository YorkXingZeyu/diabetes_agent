# 糖小智 — AI 糖尿病管理助手

面向 2 型糖尿病患者的智能健康管理工具，集成 AI 对话、血糖监测、饮食记录、用药追踪、风险评估和报告生成等功能。

## 功能

- **AI 智能对话** — 自然语言交互，自动识别血糖值并记录，支持 DeepSeek-Chat（V3）和 DeepSeek-Reasoner（R1）双模型
- **多维度记录** — 血糖、饮食、用药、运动、就诊，全方位健康数据追踪
- **实时风险评估** — 低血糖/高血糖分级预警，酮症风险检测，四种急救预案
- **数据分析** — 黎明现象、餐后峰值、运动应激反应等行为模式识别
- **健康报告** — 生成 TXT/HTML 格式报告，支持邮件发送
- **定时提醒** — 用药、饮食、运动定时提醒，通过 QQ 邮箱推送
- **医院查询** — 基于百度地图 API 搜索附近内分泌科

## 安装

```bash
# 克隆仓库
git clone https://github.com/YorkXingZeyu/diabetes_agent.git
cd diabetes_agent

# 安装依赖
pip install -r requirements.txt
```

## 配置

需要在环境变量或 `.env` 文件中配置：

| 变量 | 必填 | 说明 |
|---|---|---|
| `DEEPSEEK_API_KEY` | 是 | DeepSeek API 密钥，用于 AI 对话 |
| `BAIDU_MAP_AK` | 否 | 百度地图 API Key，用于医院查询 |
| QQ 邮箱配置 | 否 | 用于提醒邮件推送 |

## 启动

### 方式一：Windows 快捷启动（推荐）

双击 `启动糖小智.pyw`，自动安装依赖、释放端口、打开浏览器。

### 方式二：命令行启动

```bash
streamlit run app.py --server.port 8501
```

然后浏览器打开 http://localhost:8501

### 加载示例数据

```bash
python seed_data.py  # 生成 28 天模拟患者数据
```

## 技术栈

| 类别 | 技术 |
|---|---|
| 前端 | Streamlit + Plotly + Matplotlib |
| AI 模型 | DeepSeek（通过 OpenAI 兼容 API） |
| 数据库 | SQLite（本地存储，`~/.diabetes_agent/data.db`） |
| 地图服务 | 百度地图 API |
| 邮件推送 | QQ 邮箱 SMTP |

## 项目结构

```
diabetes_agent/
├── app.py               # Streamlit 主界面（首页/记录/分析/报告/对话/提醒/医院/设置）
├── tools.py             # 9 个 AI 工具（血糖记录、饮食分析、风险评估、报告生成等）
├── db.py                # SQLite 数据层（6 张表：血糖/饮食/用药/运动/提醒/就诊）
├── email_service.py     # QQ 邮箱 SMTP 集成
├── map_service.py       # 百度地图 API（地理编码 + 医院搜索）
├── seed_data.py         # 28 天模拟数据生成器
├── build_html.py        # HTML 报告模板构建
├── build_parts/         # HTML 报告各章节模板
├── 功能说明.html         # 功能说明文档
├── 启动糖小智.pyw        # Windows 一键启动脚本
└── requirements.txt     # 依赖清单
```

## 核心指标

| 指标 | 说明 |
|---|---|
| TIR（达标时间比） | 血糖在 3.9–10.0 mmol/L 的时间占比 |
| TBR（低于范围比） | 血糖 < 3.9 mmol/L 的时间占比 |
| TAR（高于范围比） | 血糖 > 10.0 mmol/L 的时间占比 |
| CV%（变异系数） | 血糖波动程度 |
| 用药依从性 | 按时服药的比例 |

## License

MIT
