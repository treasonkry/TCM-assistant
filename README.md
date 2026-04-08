# 力量举规划系统

一个基于RAG（检索增强生成）和多Agent架构的智能力量举训练规划系统，能够根据用户的训练数据、当前状态和目标，自动生成并动态调整周期化训练计划。

## 项目特点

- **多Agent协作**: 评估师、周期规划师、专项教练、康复专家、动态调整师协同工作
- **RAG知识库**: 周期化理论、训练计划模板、动作技术三大知识库
- **LangGraph编排**: 智能的工作流管理和状态传递
- **动态调整**: 根据训练反馈自动调整后续计划
- **个性化**: 根据用户水平和目标定制训练计划

## 核心功能

### 1. 用户评估
- 分析用户当前训练水平（新手/中级/高级）
- 评估深蹲、卧推、硬拉能力
- 识别伤病风险和限制因素
- 提供详细的用户画像

### 2. 周期规划
- 制定宏观周期化训练计划
- 分为积累期、强度期、峰值期
- 确定训练频率和强度安排
- 输出详细的周计划框架

### 3. 专项指导
- 深蹲专项教练
- 卧推专项教练
- 硬拉专项教练
- 提供技术要点和辅助动作建议

### 4. 恢复管理
- 评估疲劳度和过度训练风险
- 提供休息、饮食、睡眠建议
- 监控恢复指标
- 预防伤病

### 5. 动态调整
- 根据RPE/RIR反馈调整计划
- 自动调整重量和容量
- 识别技术问题
- 优化后续训练安排

## 技术架构

```
用户输入
    ↓
评估师Agent → 分析用户水平
    ↓
周期规划师Agent → 制定周期计划
    ↓
专项教练Agent（并行）→ 深蹲/卧推/硬拉专项指导
    ↓
康复专家Agent → 恢复建议
    ↓
整合输出 → 完整训练计划
    ↓
动态调整Agent（可选）→ 根据反馈调整
```

## 快速开始

### 环境要求

- Python 3.9+
- OpenAI API Key

### 安装

1. 克隆项目
```bash
git clone <repository-url>
cd TCM-assistant
```

2. 安装依赖
```bash
pip install -r requirements.txt
```

3. 配置环境变量
```bash
cp .env.example .env
# 编辑.env文件，设置OPENAI_API_KEY
```

4. 运行系统
```bash
python main.py
```

### 使用示例

```python
from workflow import PowerliftingPlanningSystem
from utils.plan_formatter import TrainingPlanFormatter

# 初始化系统
system = PowerliftingPlanningSystem(api_key="your_api_key", model="gpt-4")
system.initialize(use_rag=True)

# 创建训练计划
user_input = "我目前深蹲100kg 5x5，卧推70kg 5x5，硬拉120kg 5x5，体重75kg，训练1年"
user_goal = "想在三个月内深蹲突破120kg"

result = system.create_training_plan(user_input, user_goal)

# 显示计划
formatted_plan = TrainingPlanFormatter.format_plan_for_display(result["final_plan"])
print(formatted_plan)

# 根据反馈调整
feedback = "本周训练完成度80%，深蹲感觉比较吃力，RPE 9"
adjustment_result = system.adjust_training_plan(user_input, user_goal, feedback)
```

## 项目结构

```
TCM-assistant/
├── agents/              # Agent模块
├── rag/                 # RAG知识库模块
├── langgraph/           # LangGraph编排层
├── models/              # 数据模型
├── utils/               # 工具函数
├── config/              # 配置文件
├── examples/            # 示例代码
├── data/                # 数据目录
├── docs/                # 文档
├── main.py              # 主程序
└── requirements.txt     # 依赖列表
```

## 核心模块

### Agent模块

- **BaseAgent**: Agent基类，定义统一接口
- **AssessmentAgent**: 评估用户训练水平
- **PeriodizationAgent**: 制定周期化计划
- **SpecialistCoachAgent**: 专项训练指导
- **RecoveryAgent**: 恢复和疲劳管理
- **DynamicAdjustmentAgent**: 动态调整计划

### RAG模块

- **PeriodizationTheoryRAG**: 周期化理论知识库
- **TrainingPlanTemplateRAG**: 训练计划模板库
- **TechniqueKnowledgeRAG**: 动作技术知识库
- **RAGManager**: 统一管理所有知识库

### LangGraph模块

- **PowerliftingWorkflow**: 多Agent工作流定义
- **PowerliftingPlanningSystem**: 系统主类

## 知识库内容

### 周期化理论库
- 周期化训练基础理论
- 线性周期化方法
- 波动周期化方法
- 超量恢复原理
- RPE/RIR应用

### 训练计划模板库
- Starting Strength（新手）
- 5/3/1（中级）
- Smolov Jr.（专项）
- Sheiko（高级）
- Candito 6-Week（中级）

### 动作技术库
- 深蹲/卧推/硬拉技术要点
- 常见错误和纠正
- 伤病预防策略
- 辅助训练推荐

## 开发文档

详细的开发文档请参考 [docs/DEVELOPMENT_GUIDE.md](docs/DEVELOPMENT_GUIDE.md)

包含以下内容：
- 模块详细说明
- 实现要点
- 扩展指南
- 测试指南
- 部署指南
- 常见问题

## 示例代码

更多使用示例请参考 [examples/usage_examples.py](examples/usage_examples.py)

## 配置说明

环境变量配置请参考 [.env.example](.env.example)

主要配置项：
- OPENAI_API_KEY: OpenAI API密钥
- OPENAI_MODEL: 使用的模型（默认gpt-4）
- VECTOR_STORE_PATH: 向量数据库存储路径
- RAG_CHUNK_SIZE: 文档分割大小
- RAG_TOP_K: 检索返回的文档数量

## 依赖项

主要依赖：
- langchain: 大语言模型应用框架
- langgraph: 多Agent编排
- openai: OpenAI API
- faiss-cpu: 向量数据库
- pydantic: 数据验证

完整依赖列表请参考 [requirements.txt](requirements.txt)

## 待实现功能

- [ ] 更多训练计划模板
- [ ] 更智能的调整算法
- [ ] 训练进度跟踪
- [ ] 数据可视化
- [ ] 用户界面
- [ ] 移动端支持
- [ ] 多语言支持
- [ ] 社区分享功能

## 贡献指南

欢迎贡献代码、报告问题或提出建议！

1. Fork项目
2. 创建特性分支
3. 提交更改
4. 推送到分支
5. 创建Pull Request

## 许可证

MIT License

## 联系方式

如有问题或建议，请通过以下方式联系：
- GitHub Issues
- Email: your.email@example.com

## 致谢

感谢以下开源项目和资源：
- LangChain
- LangGraph
- OpenAI
- FAISS
- 力量训练相关书籍和研究

---

**注意**: 本项目为实习项目，用于展示RAG和多Agent架构的应用能力。使用前请确保有合法的OpenAI API Key，并遵守相关使用条款。
