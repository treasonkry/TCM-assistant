# 力量举规划系统 - 开发文档

## 项目概述

这是一个基于RAG（检索增强生成）和多Agent架构的智能力量举训练规划系统。系统能够根据用户的训练数据、当前状态和目标，自动生成并动态调整周期化训练计划。

### 核心功能

1. **用户评估** - 分析用户当前训练水平和状态
2. **周期规划** - 制定宏观周期化训练计划
3. **专项指导** - 针对深蹲/卧推/硬拉提供专项训练建议
4. **恢复管理** - 评估疲劳度，提供恢复建议
5. **动态调整** - 根据训练反馈自动调整后续计划

### 技术栈

- **LangChain** - 大语言模型应用框架
- **LangGraph** - 多Agent编排和工作流管理
- **OpenAI GPT-4** - 核心大语言模型
- **FAISS** - 向量数据库，用于RAG知识检索
- **Pydantic** - 数据验证和模型定义

## 项目结构

```
TCM-assistant/
├── agents/                    # Agent模块
│   ├── base_agent.py         # Agent基类
│   ├── assessment_agent.py   # 评估师Agent
│   ├── periodization_agent.py # 周期规划师Agent
│   ├── specialist_coach_agent.py # 专项教练Agent
│   ├── recovery_agent.py     # 康复恢复Agent
│   ├── dynamic_adjustment_agent.py # 动态调整Agent
│   └── __init__.py
├── rag/                       # RAG知识库模块
│   ├── base_rag.py           # RAG基类
│   ├── periodization_rag.py  # 周期化理论库
│   ├── training_plan_rag.py  # 训练计划模板库
│   ├── technique_rag.py      # 动作技术库
│   ├── rag_manager.py        # RAG管理器
│   └── __init__.py
├── langgraph/                 # LangGraph编排层
│   ├── powerlifting_workflow.py # 工作流定义
│   ├── powerlifting_system.py # 系统主类
│   └── __init__.py
├── models/                    # 数据模型
│   └── data_models.py        # Pydantic数据模型
├── utils/                     # 工具函数
│   ├── data_extractor.py     # 数据提取工具
│   └── plan_formatter.py     # 计划格式化工具
├── config/                    # 配置文件
│   └── settings.py           # 配置管理
├── examples/                  # 示例代码
│   └── usage_examples.py     # 使用示例
├── data/                      # 数据目录
│   └── knowledge/            # 知识库数据
├── main.py                    # 主程序入口
├── requirements.txt           # 依赖列表
└── .env.example              # 环境变量示例
```

## 模块详细说明

### 1. Agent模块 (agents/)

#### BaseAgent (base_agent.py)
**功能**: 所有Agent的基类，定义了Agent的基本接口

**核心方法**:
- `build_prompt()`: 构建提示词模板（子类必须实现）
- `process()`: 处理输入数据（子类必须实现）
- `invoke()`: 调用Agent执行任务

**实现要点**:
- 使用LangChain的ChatPromptTemplate构建提示词
- 使用ChatOpenAI作为大语言模型
- 提供统一的输入输出接口

#### AssessmentAgent (assessment_agent.py)
**功能**: 评估用户当前训练水平和状态

**输入**: 用户训练数据（深蹲、卧推、硬拉的重量、次数、组数）

**输出**: 
- 训练水平评估（新手/中级/高级）
- 当前能力分析
- 优势分析
- 改进空间
- 风险评估

**实现要点**:
- 从用户输入中提取关键信息
- 根据训练数据判断训练水平
- 识别潜在的伤病风险
- 提供详细的用户画像

**待实现功能**:
- [ ] 更精确的训练水平判断算法
- [ ] 伤病历史分析
- [ ] 训练年限推断优化

#### PeriodizationAgent (periodization_agent.py)
**功能**: 制定宏观周期化训练计划

**输入**: 用户评估结果、训练目标

**输出**:
- 总周期时长
- 周期阶段划分（积累期、强度期、峰值期）
- 每周训练频率
- 主项动作安排
- 辅助动作建议

**实现要点**:
- 结合周期化理论知识
- 根据用户水平选择合适的周期化方法
- 平衡强度和容量的关系
- 输出详细的周计划框架

**待实现功能**:
- [ ] 多种周期化方法选择（线性/波动/板块）
- [ ] 更精确的强度递进计算
- [ ] 个性化周期调整

#### SpecialistCoachAgent (specialist_coach_agent.py)
**功能**: 针对深蹲/卧推/硬拉提供专项训练指导

**输入**: 周期规划、用户评估

**输出**:
- 专项主项安排
- 技术要点
- 辅助动作安排
- 注意事项

**实现要点**:
- 每个专项有自己的知识库
- 提供技术要点和常见错误纠正
- 推荐合适的辅助动作
- 确保训练安排符合周期化原则

**待实现功能**:
- [ ] 更详细的技术分析
- [ ] 个性化辅助动作推荐
- [ ] 技术改进建议

#### RecoveryAgent (recovery_agent.py)
**功能**: 评估疲劳度，提供恢复建议

**输入**: 用户评估、训练计划、历史训练数据

**输出**:
- 疲劳度评估
- 过度训练风险评估
- 恢复建议（休息、饮食、睡眠）
- 监控指标

**实现要点**:
- 分析训练频率、强度和容量
- 评估疲劳积累情况
- 预警过度训练风险
- 提供科学的恢复建议

**待实现功能**:
- [ ] 疲劳度量化算法
- [ ] 恢复效果跟踪
- [ ] 个性化恢复方案

#### DynamicAdjustmentAgent (dynamic_adjustment_agent.py)
**功能**: 根据用户训练反馈调整后续计划

**输入**: 当前训练计划、训练反馈、历史数据

**输出**:
- 训练效果评估
- 各项动作的调整建议
- 下周计划调整

**实现要点**:
- 分析RPE/RIR反馈
- 评估当前计划的适用性
- 根据反馈调整重量和容量
- 识别需要调整的技术问题

**待实现功能**:
- [ ] 更智能的调整算法
- [ ] 历史数据学习
- [ ] 预测性调整建议

### 2. RAG模块 (rag/)

#### BaseRAG (base_rag.py)
**功能**: 所有RAG知识库的基类

**核心方法**:
- `load_documents()`: 加载文档（子类必须实现）
- `build_knowledge_base()`: 构建知识库
- `search()`: 相似度搜索
- `add_documents()`: 添加文档

**实现要点**:
- 使用FAISS作为向量数据库
- 使用OpenAI Embeddings生成向量
- 支持文档分割和向量化
- 提供持久化存储

#### PeriodizationTheoryRAG (periodization_rag.py)
**功能**: 周期化理论知识库

**知识来源**:
- 周期化训练基础理论
- 线性周期化方法
- 波动周期化方法
- 超量恢复原理
- RPE/RIR应用

**实现要点**:
- 按训练水平分类存储
- 支持按级别检索
- 混合检索策略

**待扩展内容**:
- [ ] 更多周期化理论
- [ ] 学术论文摘要
- [ ] 案例研究

#### TrainingPlanTemplateRAG (training_plan_rag.py)
**功能**: 训练计划模板库

**知识来源**:
- Starting Strength（新手）
- 5/3/1（中级）
- Smolov Jr.（专项）
- Sheiko（高级）
- Candito 6-Week（中级）

**实现要点**:
- 按训练水平分类
- 按目标分类（力量/增肌/专项）
- 提供详细的计划描述

**待扩展内容**:
- [ ] 更多训练计划模板
- [ ] 用户自定义计划
- [ ] 计划效果评价

#### TechniqueKnowledgeRAG (technique_rag.py)
**功能**: 动作技术知识库

**知识来源**:
- 深蹲/卧推/硬拉技术要点
- 常见错误和纠正
- 伤病预防策略
- 辅助训练推荐

**实现要点**:
- 按动作分类
- 按难度分级
- 提供详细的指导

**待扩展内容**:
- [ ] 更多动作细节
- [ ] 视频分析结果
- [ ] 用户案例

#### RAGManager (rag_manager.py)
**功能**: 统一管理所有RAG知识库

**核心方法**:
- `initialize_all()`: 初始化所有知识库
- `get_periodization_theory()`: 获取周期化理论
- `get_training_templates()`: 获取训练模板
- `get_exercise_technique()`: 获取动作技术
- `search_all_knowledge()`: 全库搜索

**实现要点**:
- 统一的初始化接口
- 跨库搜索能力
- 持久化支持

### 3. LangGraph模块 (langgraph/)

#### PowerliftingWorkflow (powerlifting_workflow.py)
**功能**: 定义多Agent工作流

**工作流**:
1. 评估师 → 分析用户水平
2. 周期规划师 → 制定周期计划
3. 专项教练（并行）→ 深蹲/卧推/硬拉专项指导
4. 康复专家 → 恢复建议
5. 整合输出 → 生成完整计划
6. 动态调整 → 根据反馈调整（可选）

**实现要点**:
- 使用LangGraph的StateGraph
- 定义状态传递机制
- 实现条件分支
- 支持循环调整

#### PowerliftingPlanningSystem (powerlifting_system.py)
**功能**: 系统主类，提供统一接口

**核心方法**:
- `initialize()`: 初始化系统
- `create_training_plan()`: 创建训练计划
- `adjust_training_plan()`: 调整训练计划
- `get_knowledge()`: 查询知识库

**实现要点**:
- 管理所有Agent实例
- 协调RAG知识库
- 提供简单的API接口

### 4. 数据模型 (models/)

#### 数据模型定义 (data_models.py)
**功能**: 使用Pydantic定义数据模型

**主要模型**:
- UserProfile: 用户档案
- ExerciseData: 动作数据
- TrainingSession: 训练记录
- TrainingPlan: 训练计划
- FeedbackData: 反馈数据
- ProgressTracking: 进度跟踪
- TrainingAdjustment: 训练调整

**实现要点**:
- 数据验证
- 类型提示
- 默认值设置

### 5. 工具模块 (utils/)

#### DataExtractor (data_extractor.py)
**功能**: 从文本中提取结构化数据

**核心方法**:
- `extract_user_info()`: 提取用户信息
- `extract_feedback()`: 提取训练反馈
- `calculate_training_level()`: 计算训练水平
- `estimate_1rm()`: 估算1RM

**实现要点**:
- 使用正则表达式
- 多种1RM估算公式
- 训练水平判断算法

#### PlanFormatter (plan_formatter.py)
**功能**: 格式化和导出训练计划

**核心方法**:
- `format_plan_for_display()`: 格式化显示
- `format_weekly_plan()`: 格式化周计划
- `format_adjustment()`: 格式化调整
- `export_to_json()`: 导出JSON
- `export_to_markdown()`: 导出Markdown

**实现要点**:
- 多种输出格式
- 美观的排版
- 完整的信息展示

## 开发指南

### 环境配置

1. **安装依赖**:
```bash
pip install -r requirements.txt
```

2. **配置环境变量**:
```bash
cp .env.example .env
# 编辑.env文件，设置OPENAI_API_KEY
```

3. **运行系统**:
```bash
python main.py
```

### 扩展Agent

要添加新的Agent，按照以下步骤：

1. **创建Agent类**:
```python
from agents.base_agent import BaseAgent
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

class NewAgent(BaseAgent):
    def __init__(self, llm=None):
        super().__init__("Agent名称", llm)
        self.build_prompt()
        self.build_chain()
    
    def build_prompt(self):
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", "你的系统提示词"),
            ("user", "{input_data}")
        ])
        return self.prompt_template
    
    def build_chain(self):
        from langchain_core.output_parsers import StrOutputParser
        self.chain = self.prompt_template | self.llm | StrOutputParser()
    
    def process(self, input_data):
        result = self.chain.invoke({"input_data": input_data})
        return {
            "agent_name": self.name,
            "result": result
        }
```

2. **注册到系统**:
在`langgraph/powerlifting_system.py`的`_initialize_agents`方法中添加：
```python
self.agents["new_agent"] = NewAgent(llm=self.llm)
```

3. **集成到工作流**:
在`langgraph/powerlifting_workflow.py`中添加节点和边：
```python
self.workflow.add_node("new_agent", self._new_agent_node)
self.workflow.add_edge("previous_node", "new_agent")
```

### 扩展RAG知识库

要添加新的知识库，按照以下步骤：

1. **创建RAG类**:
```python
from rag.base_rag import BaseRAG
from langchain_core.documents import Document

class NewRAG(BaseRAG):
    def __init__(self):
        super().__init__("知识库名称")
    
    def load_documents(self):
        documents = []
        knowledge_items = [
            {
                "title": "知识标题",
                "content": "知识内容",
                "tags": ["标签1", "标签2"]
            }
        ]
        
        for item in knowledge_items:
            doc = Document(
                page_content=item["content"],
                metadata={
                    "title": item["title"],
                    "tags": item["tags"],
                    "source": "知识库名称"
                }
            )
            documents.append(doc)
        
        return documents
    
    def build_knowledge_base(self):
        raw_documents = self.load_documents()
        split_documents = self.split_documents(raw_documents)
        self.create_vector_store(split_documents)
```

2. **注册到管理器**:
在`rag/rag_manager.py`中添加：
```python
self.new_rag = NewRAG()

def initialize_all(self):
    # 现有初始化代码
    self.new_rag.build_knowledge_base()
```

### 自定义工作流

要修改工作流逻辑，编辑`langgraph/powerlifting_workflow.py`：

1. **添加新节点**:
```python
self.workflow.add_node("node_name", self._node_function)
```

2. **定义节点函数**:
```python
def _node_function(self, state):
    # 处理逻辑
    return state
```

3. **添加边**:
```python
self.workflow.add_edge("from_node", "to_node")
```

4. **添加条件边**:
```python
self.workflow.add_conditional_edges(
    "node_name",
    self._condition_function,
    {
        "condition1": "target_node1",
        "condition2": "target_node2"
    }
)
```

## 实现要点

### Agent优化

1. **提示词工程**:
   - 明确角色定义
   - 提供清晰的输出格式
   - 包含相关背景知识
   - 使用示例引导

2. **链式调用**:
   - 合理使用LangChain的链式操作
   - 添加中间处理步骤
   - 错误处理和重试机制

3. **状态管理**:
   - 清晰定义输入输出格式
   - 保持状态一致性
   - 支持状态回溯

### RAG优化

1. **文档质量**:
   - 确保知识准确性和权威性
   - 定期更新知识库
   - 添加元数据标签

2. **检索策略**:
   - 优化chunk大小和重叠
   - 调整top_k参数
   - 使用混合检索

3. **性能优化**:
   - 缓存向量数据库
   - 批量处理文档
   - 异步加载

### 工作流优化

1. **并行处理**:
   - 识别可并行执行的节点
   - 使用LangGraph的并行能力
   - 合理分配资源

2. **错误处理**:
   - 添加节点级别的错误处理
   - 提供降级方案
   - 记录详细日志

3. **性能监控**:
   - 跟踪节点执行时间
   - 监控资源使用
   - 优化瓶颈节点

## 测试指南

### 单元测试

为每个模块编写单元测试：

```python
import pytest
from agents.assessment_agent import AssessmentAgent

def test_assessment_agent():
    agent = AssessmentAgent()
    result = agent.invoke({
        "user_input": "我深蹲100kg 5x5，卧推70kg 5x5"
    })
    assert "assessment" in result
    assert "user_profile" in result
```

### 集成测试

测试整个工作流：

```python
from workflow import PowerliftingPlanningSystem

def test_full_workflow():
    system = PowerliftingPlanningSystem(api_key="test_key")
    system.initialize(use_rag=False)
    
    result = system.create_training_plan(
        "我深蹲100kg 5x5",
        "想突破120kg"
    )
    
    assert "final_plan" in result
    assert "messages" in result
```

### 性能测试

测试系统性能：

```python
import time

def test_performance():
    system = PowerliftingPlanningSystem(api_key="test_key")
    system.initialize()
    
    start = time.time()
    result = system.create_training_plan("test", "test")
    duration = time.time() - start
    
    assert duration < 30  # 应该在30秒内完成
```

## 部署指南

### 本地部署

1. **环境准备**:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

2. **配置**:
```bash
cp .env.example .env
# 编辑.env文件
```

3. **运行**:
```bash
python main.py
```

### Docker部署

1. **创建Dockerfile**:
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
CMD ["python", "main.py"]
```

2. **构建镜像**:
```bash
docker build -t powerlifting-system .
```

3. **运行容器**:
```bash
docker run -e OPENAI_API_KEY=your_key powerlifting-system
```

### API部署

使用FastAPI创建API接口：

```python
from fastapi import FastAPI
from workflow import PowerliftingPlanningSystem

app = FastAPI()
system = PowerliftingPlanningSystem()

@app.on_event("startup")
async def startup():
    system.initialize()

@app.post("/create-plan")
async def create_plan(user_input: str, goal: str):
    result = system.create_training_plan(user_input, goal)
    return result
```

## 常见问题

### Q1: 如何提高Agent的响应质量？

A: 优化提示词，提供更多上下文信息，使用few-shot learning，调整temperature参数。

### Q2: RAG检索结果不相关怎么办？

A: 优化文档分割，调整chunk大小，改进元数据，使用混合检索，添加重排序。

### Q3: 如何处理Agent的错误？

A: 添加错误处理逻辑，提供降级方案，记录详细日志，实现重试机制。

### Q4: 系统性能如何优化？

A: 使用缓存，优化数据库查询，并行处理，异步操作，资源池化。

### Q5: 如何扩展知识库？

A: 添加新的文档，改进文档质量，使用自动化工具，定期更新知识库。

## 下一步计划

1. **功能增强**:
   - 添加更多训练计划模板
   - 实现更智能的调整算法
   - 支持用户自定义计划
   - 添加训练进度跟踪

2. **性能优化**:
   - 优化RAG检索性能
   - 减少Agent响应时间
   - 实现缓存机制
   - 优化数据库查询

3. **用户体验**:
   - 改进输出格式
   - 添加可视化界面
   - 支持多语言
   - 提供移动端支持

4. **数据分析**:
   - 收集用户反馈
   - 分析训练效果
   - 优化推荐算法
   - 生成分析报告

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

---

**注意**: 本文档为开发指南，具体实现细节请参考源代码。建议在实际开发中结合代码和文档一起使用。
