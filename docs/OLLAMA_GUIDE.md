# Ollama本地模型配置指南

## 📋 概述

本项目现在支持使用Ollama本地模型进行训练计划生成，无需使用OpenAI API，适合本地测试和开发。

## 🔧 配置步骤

### 1. 安装Ollama

访问 [Ollama官网](https://ollama.com/) 下载并安装Ollama。

### 2. 拉取模型

```bash
# 拉取大语言模型
ollama pull qwen3:8b

# 拉取嵌入模型
ollama pull nomic-embed-text:137m-v1.5-fp16
```

### 3. 验证模型安装

```bash
# 查看已安装的模型
ollama list
```

你应该看到：
```
NAME                               ID              SIZE      MODIFIED    
nomic-embed-text:137m-v1.5-fp16    0a109f422b47    274 MB    5 weeks ago    
qwen3:8b                           500a1f067a9f    5.2 GB    5 weeks ago    
```

### 4. 安装Python依赖

```bash
pip install -r requirements.txt
```

确保 `requirements.txt` 包含：
```
langchain-ollama==0.2.0
```

### 5. 配置环境变量

创建 `.env` 文件（从 `.env.example` 复制）：

```bash
cp .env.example .env
```

`.env` 文件中的Ollama配置：

```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=qwen3:8b
OLLAMA_TEMPERATURE=0.7
OLLAMA_MAX_TOKENS=2000

OLLAMA_EMBEDDING_MODEL=nomic-embed-text:137m-v1.5-fp16
```

## 🚀 使用方法

### 方法1: 使用测试脚本

```bash
python test_ollama.py
```

选择选项1使用Ollama本地模型。

### 方法2: 在代码中使用

```python
from workflow import PowerliftingPlanningSystem
from utils.plan_formatter import TrainingPlanFormatter

# 使用Ollama本地模型
system = PowerliftingPlanningSystem(use_ollama=True)
system.initialize(use_rag=True)

user_input = "我目前深蹲100kg 5x5，卧推70kg 5x5，硬拉120kg 5x5，体重75kg，训练1年"
user_goal = "想在三个月内深蹲突破120kg"

result = system.create_training_plan(user_input, user_goal)
print(TrainingPlanFormatter.format_plan_for_display(result["final_plan"]))
```

### 方法3: 切换到OpenAI

```python
from workflow import PowerliftingPlanningSystem
import os
from dotenv import load_dotenv

load_dotenv()

# 使用OpenAI GPT-4
system = PowerliftingPlanningSystem(
    api_key=os.getenv("OPENAI_API_KEY"),
    model="gpt-4",
    use_ollama=False
)
system.initialize(use_rag=True)

# ... 后续代码相同
```

## 📊 模型对比

| 特性 | Ollama (qwen3:8b) | OpenAI (gpt-4) |
|------|------------------|----------------|
| 成本 | 免费 | 按使用付费 |
| 速度 | 较快（本地运行） | 较快（云端） |
| 质量 | 良好 | 优秀 |
| 网络要求 | 无需网络 | 需要网络 |
| 隐私 | 完全本地 | 数据上传到云端 |
| 适用场景 | 本地测试、开发 | 生产环境、高质量需求 |

## 🎯 推荐使用场景

### 使用Ollama的情况：
- 本地开发和测试
- 需要保护数据隐私
- 没有OpenAI API预算
- 快速原型验证

### 使用OpenAI的情况：
- 生产环境部署
- 需要最高质量输出
- 有API预算
- 需要更强的推理能力

## 🔍 故障排查

### 问题1: 连接Ollama失败

**错误信息**: `ConnectionError: Failed to connect to Ollama server`

**解决方案**:
```bash
# 检查Ollama是否运行
ollama serve

# 在另一个终端测试
curl http://localhost:11434/api/generate -d '{"model":"qwen3:8b","prompt":"test"}'
```

### 问题2: 模型未找到

**错误信息**: `Model 'qwen3:8b' not found`

**解决方案**:
```bash
# 拉取缺失的模型
ollama pull qwen3:8b
ollama pull nomic-embed-text:137m-v1.5-fp16

# 验证安装
ollama list
```

### 问题3: 嵌入模型错误

**错误信息**: `Embedding model not found`

**解决方案**:
确保 `.env` 文件中的 `OLLAMA_EMBEDDING_MODEL` 配置正确：
```env
OLLAMA_EMBEDDING_MODEL=nomic-embed-text:137m-v1.5-fp16
```

### 问题4: 内存不足

**错误信息**: `Out of memory`

**解决方案**:
- 使用更小的模型（如 `qwen3:4b`）
- 减少并发请求
- 关闭其他占用内存的程序

## 📝 学习建议

### 对于学习项目：
1. **第1周**: 使用Ollama进行本地测试，快速迭代
2. **第2周**: 对比Ollama和OpenAI的输出质量
3. **第3周**: 根据需要选择合适的模型

### 对于简历展示：
- 可以说："项目支持多种LLM后端，包括OpenAI GPT-4和本地Ollama模型"
- 展示技术灵活性：能够根据不同场景选择合适的模型
- 强调成本优化：使用本地模型降低开发和测试成本

## 🎓 技术亮点

在简历中可以这样描述：

```
技术实现：
- 实现了LLM工厂模式，支持多种LLM后端（OpenAI、Ollama）
- 使用Ollama本地模型进行开发和测试，降低API成本
- 支持动态切换LLM后端，提高系统灵活性
- 实现了本地嵌入模型，完全离线运行RAG知识库
```

## 📚 相关文档

- [Ollama官方文档](https://ollama.com/docs)
- [LangChain Ollama集成](https://python.langchain.com/docs/integrations/llms/ollama/)
- [项目主README](../README.md)
- [快速开始指南](QUICK_START.md)
