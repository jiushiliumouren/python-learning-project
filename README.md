# Python 学习项目 🐍

从零开始学习 Python 编程，涵盖基础语法、文件操作、JSON 数据处理，以及基于 Streamlit 的 AI 聊天应用。

## 项目结构

```
├── ai_chatbot/          # AI 聊天应用（Streamlit）
│   ├── ai_chat.py       # AI 智能伴侣（带侧边栏、会话管理）
│   ├── ai_companion.py  # AI 伴侣基础版
│   └── ai_first_class.py # Streamlit 入门页面
├── basics/              # Python 基础语法学习
│   ├── python_basics.py  # 变量、字符串、函数、集合等
│   ├── json_learning.py  # JSON 读写操作
│   └── file_operations.py # 文件读写操作
└── resources/           # 静态资源文件
    ├── user.json
    ├── 下载.webp
    └── 读取文件入门
```

## 环境准备

```bash
# 创建虚拟环境
python -m venv .venv

# 激活虚拟环境
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

## 运行 AI 聊天应用

```bash
# 设置 DeepSeek API Key
set DEEPSEEK_API_KEY=your_api_key_here    # Windows
# export DEEPSEEK_API_KEY=your_api_key_here  # Mac/Linux

# 启动应用
streamlit run ai_chatbot/ai_chat.py
```

## 学习内容

- **Python 基础**：变量、数据类型、字符串操作、条件判断、循环
- **数据结构**：列表、元组、字典、集合
- **函数**：定义、参数传递、返回值、嵌套调用、不定长参数
- **文件操作**：with open 语法、文件读写模式
- **JSON 处理**：json.dump / json.load
- **Streamlit**：页面配置、聊天界面、侧边栏、会话状态管理
- **AI 集成**：通过 OpenAI SDK 调用 DeepSeek 大模型
