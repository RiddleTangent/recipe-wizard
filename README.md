# 🧙‍♂️ 食谱魔法师 (Recipe Wizard)

一个简单有趣的 AI 驱动食谱生成器，根据你有的食材推荐合适的食谱！

## ✨ 功能特点

- 🥗 **智能匹配**：根据你输入的食材，自动匹配可以制作的食谱
- 🎲 **随机推荐**：不知道吃什么？试试随机推荐功能！
- 📱 **响应式设计**：支持手机和电脑访问
- 🎨 **美观界面**：渐变背景，卡片式布局

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行应用

```bash
python app.py
```

### 3. 访问应用

打开浏览器，访问 `http://localhost:5000`

## 📖 使用说明

1. 在输入框中添加你有的食材（例如：番茄、鸡蛋、土豆）
2. 点击「🔍 查找食谱」按钮
3. 查看匹配到的食谱列表
4. 或者点击「🎲 随机推荐一个食谱」试试运气！

## 📁 项目结构

```
recipe-wizard/
├── app.py              # 主应用文件
├── requirements.txt    # Python 依赖
├── README.md          # 说明文档
└── templates/
    └── index.html     # 前端页面
```

## 🛠️ 技术栈

- **后端**：Flask (Python)
- **前端**：HTML + CSS + JavaScript
- **样式**：渐变背景，卡片式设计

## 📝 自定义食谱

你可以在 `app.py` 中的 `recipes` 列表里添加你自己的食谱！

```python
recipes = [
    {
        "name": "你的食谱名称",
        "ingredients": ["食材1", "食材2", "食材3"],
        "instructions": [
            "步骤1",
            "步骤2",
            "步骤3"
        ],
        "time": "烹饪时间",
        "difficulty": "难度"
    },
    # 添加更多食谱...
]
```

## 📄 许可证

Apache License 2.0

## 👨‍💻 作者

老谭 <klnhtt@126.com>

---

享受烹饪的乐趣！🍳
