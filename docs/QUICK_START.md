# 快速开始指南

本指南将帮助你快速上手力量举规划系统。

## 前置条件

- Python 3.9 或更高版本
- OpenAI API Key（如果没有，请到 https://platform.openai.com/ 申请）
- 基本的命令行操作知识

## 安装步骤

### 1. 安装Python依赖

```bash
pip install -r requirements.txt
```

如果安装速度慢，可以使用国内镜像：

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 2. 配置环境变量

复制示例配置文件：

```bash
cp .env.example .env
```

编辑 `.env` 文件，设置你的 OpenAI API Key：

```
OPENAI_API_KEY=sk-your-actual-api-key-here
```

### 3. 验证安装

运行简单的测试：

```bash
python -c "import langchain; import langgraph; print('安装成功！')"
```

## 基本使用

### 方式1：使用主程序

```bash
python main.py
```

按照提示输入你的训练情况和目标，系统会生成个性化的训练计划。

### 方式2：使用Python代码

创建一个简单的脚本 `test.py`：

```python
from workflow import PowerliftingPlanningSystem
from utils.plan_formatter import TrainingPlanFormatter
import os
from dotenv import load_dotenv

load_dotenv()

# 初始化系统
system = PowerliftingPlanningSystem(
    api_key=os.getenv("OPENAI_API_KEY"),
    model="gpt-4"
)

# 初始化（包括RAG知识库）
print("正在初始化系统...")
system.initialize(use_rag=True)
print("初始化完成！")

# 创建训练计划
user_input = "我目前深蹲100kg 5x5，卧推70kg 5x5，硬拉120kg 5x5，体重75kg，训练1年"
user_goal = "想在三个月内深蹲突破120kg"

print("\n正在生成训练计划...")
result = system.create_training_plan(user_input, user_goal)

# 显示计划
formatted_plan = TrainingPlanFormatter.format_plan_for_display(result["final_plan"])
print(formatted_plan)

# 保存计划
TrainingPlanFormatter.export_to_markdown(result["final_plan"], "my_plan.md")
print("\n计划已保存到 my_plan.md")
```

运行脚本：

```bash
python test.py
```

## 输入示例

### 基本输入格式

```
我目前深蹲100kg 5x5，卧推70kg 5x5，硬拉120kg 5x5，体重75kg，训练1年
```

### 包含目标的输入

```
我目前深蹲100kg 5x5，卧推70kg 5x5，硬拉120kg 5x5，体重75kg，训练1年，
想在三个月内深蹲突破120kg
```

### 包含伤病信息的输入

```
我目前深蹲100kg 5x5，卧推70kg 5x5，硬拉120kg 5x5，体重75kg，训练1年，
右肩有旧伤，想在三个月内深蹲突破120kg
```

### 反馈输入格式

```
本周训练完成度80%，深蹲感觉比较吃力，RPE 9，
卧推和硬拉正常，RPE 7，感觉有点疲劳
```

## 输出说明

系统会生成以下内容：

1. **用户评估** - 分析你的训练水平和能力
2. **周期规划** - 详细的周期化训练计划
3. **专项指导** - 深蹲/卧推/硬拉的专项训练建议
4. **恢复建议** - 休息、饮食、睡眠等恢复指导

## 常见问题

### Q: 提示 "ModuleNotFoundError"

A: 确保已安装所有依赖：
```bash
pip install -r requirements.txt
```

### Q: 提示 "OPENAI_API_KEY not found"

A: 检查 `.env` 文件是否存在且配置正确：
```bash
cat .env
```

### Q: 生成速度很慢

A: 这是正常的，因为需要调用OpenAI API。可以尝试：
- 使用更快的模型（如gpt-3.5-turbo）
- 减少RAG知识库的使用（use_rag=False）

### Q: 生成的计划不适合我

A: 可以：
- 提供更详细的输入信息
- 使用反馈功能进行调整
- 修改Agent的提示词

## 下一步

- 阅读 [README.md](README.md) 了解项目概述
- 查看 [docs/DEVELOPMENT_GUIDE.md](docs/DEVELOPMENT_GUIDE.md) 了解详细开发文档
- 参考 [examples/usage_examples.py](examples/usage_examples.py) 查看更多示例

## 技巧和建议

1. **提供详细信息**: 输入越详细，生成的计划越个性化
2. **定期反馈**: 使用反馈功能让系统不断优化你的计划
3. **保存计划**: 定期保存训练计划，跟踪进度
4. **调整参数**: 根据需要调整温度、top_k等参数
5. **扩展知识库**: 添加更多训练计划和技术知识

## 获取帮助

如果遇到问题：

1. 查看常见问题部分
2. 阅读开发文档
3. 检查GitHub Issues
4. 联系项目维护者

祝你训练愉快！💪
