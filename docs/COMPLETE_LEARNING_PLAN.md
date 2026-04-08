# 完整学习计划 - 包含代码实现

## 🎯 学习目标
通过3周时间，完整掌握项目并实现关键功能，能够在面试中自信展示技术能力。

---

## 📅 第1周：基础理解 + 简单改进

### Day 1: 环境搭建 + 项目理解

#### 上午（2小时）
**任务1: 安装依赖并运行系统**
```bash
pip install -r requirements.txt
cp .env.example .env
# 编辑.env，填入你的OPENAI_API_KEY
python main.py
```

**任务2: 测试系统**
```python
from workflow import PowerliftingPlanningSystem
from utils.plan_formatter import TrainingPlanFormatter
import os
from dotenv import load_dotenv

load_dotenv()

system = PowerliftingPlanningSystem(
    api_key=os.getenv("OPENAI_API_KEY"),
    model="gpt-4"
)
system.initialize(use_rag=True)

user_input = "我目前深蹲100kg 5x5，卧推70kg 5x5，硬拉120kg 5x5，体重75kg，训练1年"
user_goal = "想在三个月内深蹲突破120kg"

result = system.create_training_plan(user_input, user_goal)
print(TrainingPlanFormatter.format_plan_for_display(result["final_plan"]))
```

#### 下午（2小时）
**任务3: 阅读核心代码**
- 阅读 `README.md` - 理解项目概述
- 阅读 `agents/base_agent.py` - 理解Agent基类
- 阅读 `langgraph/powerlifting_system.py` - 理解系统入口

**学习检查点**:
- [ ] 系统能正常运行
- [ ] 理解5个Agent的作用
- [ ] 理解工作流程

---

### Day 2: Agent模块深入 + 提示词优化

#### 上午（2小时）
**任务1: 深入学习AssessmentAgent**
打开 `agents/assessment_agent.py`，重点理解：
- build_prompt() - 如何构建提示词
- build_chain() - 如何创建链
- process() - 如何处理输入
- _parse_assessment() - 如何解析输出

**任务2: 优化提示词**
打开 `prompts/assessment_agent.txt`，在"你的任务是："后面添加：
```
5. 分析用户的训练年限和经验
6. 评估用户的恢复能力和时间安排
7. 识别用户的潜在优势和劣势
```

#### 下午（2小时）
**任务3: 实现改进1 - 增强评估解析**
在 `agents/assessment_agent.py` 的 `_parse_assessment` 方法中添加：

```python
def _parse_assessment(self, assessment_text: str) -> Dict[str, Any]:
    result = {
        "raw_assessment": assessment_text,
        "training_level": self._extract_field(assessment_text, "训练水平"),
        "squat_assessment": self._extract_field(assessment_text, "深蹲"),
        "bench_assessment": self._extract_field(assessment_text, "卧推"),
        "deadlift_assessment": self._extract_field(assessment_text, "硬拉")
    }
    
    result["strengths"] = self._extract_section(assessment_text, "优势分析")
    result["weaknesses"] = self._extract_section(assessment_text, "改进空间")
    result["risk_assessment"] = self._extract_section(assessment_text, "风险评估")
    
    return result

def _extract_section(self, text: str, keyword: str) -> str:
    lines = text.split('\n')
    section_lines = []
    in_section = False
    
    for line in lines:
        if keyword in line:
            in_section = True
        if in_section:
            section_lines.append(line)
            if line.strip().startswith("- ") and len(section_lines) > 1:
                if not any(kw in line for kw in ["优势分析", "改进空间", "风险评估", "训练年限"]):
                    break
    
    return '\n'.join(section_lines)
```

**学习检查点**:
- [ ] 理解Agent的工作原理
- [ ] 成功修改了提示词
- [ ] 实现了评估解析的改进
- [ ] 测试改进后的效果

---

### Day 3: RAG知识库学习 + 知识扩展

#### 上午（2小时）
**任务1: 理解RAG原理**
打开 `rag/base_rag.py`，重点理解：
- 文档加载和分割
- 向量化和存储
- 相似度搜索
- 持久化机制

**任务2: 测试RAG检索**
```python
from rag import RAGManager

rag_manager = RAGManager()
rag_manager.initialize_all()

results = rag_manager.search_all_knowledge("周期化训练 中级")
print("周期化理论：")
for i, doc in enumerate(results["periodization_theory"], 1):
    print(f"{i}. {doc[:200]}...")
```

#### 下午（2小时）
**任务3: 实现改进2 - 扩展知识库**
在 `rag/periodization_rag.py` 的 `load_documents` 方法中添加：

```python
additional_theory = [
    {
        "title": "板块周期化",
        "content": """板块周期化是现代力量训练的重要方法。

核心概念：
1. 将训练分为多个板块（通常4-8周）
2. 每个板块专注于特定的训练目标
3. 板块间有明确的过渡期
4. 逐步提高专项能力

典型板块安排：
- 积累板块：高容量，低强度
- 强化板块：中等容量，中等强度
- 力量板块：低容量，高强度
- 峰值板块：最低容量，最高强度

优点：
- 目标明确，专注性强
- 避免过度训练
- 便于进度跟踪
- 适合高级训练者""",
        "tags": ["板块周期化", "高级", "专注训练"],
        "training_level": "高级"
    }
]

for item in additional_theory:
    doc = Document(
        page_content=item["content"],
        metadata={
            "title": item["title"],
            "tags": item["tags"],
            "training_level": item["training_level"],
            "source": "周期化理论库"
        }
    )
    documents.append(doc)
```

**学习检查点**:
- [ ] 理解RAG的工作原理
- [ ] 成功测试了知识检索
- [ ] 扩展了周期化理论库
- [ ] 验证了新知识可被检索

---

### Day 4: LangGraph工作流 + 状态管理

#### 上午（2小时）
**任务1: 理解工作流编排**
打开 `langgraph/powerlifting_workflow.py`，重点理解：
- StateGraph的使用
- 节点和边的定义
- 状态传递机制
- 条件分支实现

**任务2: 可视化工作流**
```python
from workflow.powerlifting_workflow import PowerliftingWorkflow

workflow = PowerliftingWorkflow({})

print("工作流节点：")
for node in workflow.workflow.nodes:
    print(f"  - {node}")

print("\n工作流边：")
for edge in workflow.workflow.edges:
    print(f"  {edge[0]} -> {edge[1]}")
```

#### 下午（2小时）
**任务3: 实现改进3 - 添加错误处理**
在 `langgraph/powerlifting_workflow.py` 的节点方法中添加错误处理：

```python
def _assessment_node(self, state: TrainingPlanState) -> TrainingPlanState:
    assessment_agent = self.agents.get("assessment")
    if not assessment_agent:
        raise ValueError("Assessment agent not found")
    
    try:
        result = assessment_agent.invoke({
            "user_input": state["user_input"]
        })
        
        state["assessment_result"] = result
        state["messages"].append(f"评估师完成分析：{result['assessment'][:200]}...")
        
        return state
    
    except Exception as e:
        error_message = f"评估师执行失败: {str(e)}"
        state["messages"].append(error_message)
        state["assessment_result"] = {
            "agent_name": "评估师",
            "error": error_message,
            "assessment": "评估失败，请重试"
        }
        return state
```

**学习检查点**:
- [ ] 理解LangGraph的工作原理
- [ ] 能够可视化工作流结构
- [ ] 实现了错误处理机制
- [ ] 测试了错误情况下的系统行为

---

### Day 5: 数据模型 + 工具函数

#### 上午（2小时）
**任务1: 理解数据模型**
打开 `models/data_models.py`，重点理解：
- Pydantic模型的作用
- 字段验证机制
- 默认值设置
- 类型提示的使用

**任务2: 测试数据模型**
```python
from models import UserProfile, ExerciseData, TrainingPlan
from datetime import datetime

user = UserProfile(
    user_id="test_001",
    name="测试用户",
    age=25,
    weight=75.0,
    height=175.0,
    training_years=2,
    training_level="中级",
    goals=["力量提升", "突破120kg"],
    available_days=4
)

print(f"用户档案: {user}")
print(f"验证通过: {user.model_dump_json()}")
```

#### 下午（2小时）
**任务3: 实现改进4 - 增强数据提取**
在 `utils/data_extractor.py` 中添加新方法：

```python
@staticmethod
def extract_training_history(user_input: str) -> Dict[str, Any]:
    result = {
        "previous_cycles": [],
        "best_performances": {},
        "injury_history": []
    }
    
    cycle_match = re.search(r'之前.*?(\d+)\s*周.*?计划', user_input)
    if cycle_match:
        result["previous_cycles"].append({
            "duration": cycle_match.group(1),
            "type": "力量训练"
        })
    
    best_squat = re.search(r'深蹲.*?个人最佳.*?(\d+\.?\d*)\s*kg', user_input)
    if best_squat:
        result["best_performances"]["squat"] = float(best_squat.group(1))
    
    injury_keywords = ["肩伤", "腰伤", "膝伤", "旧伤"]
    for keyword in injury_keywords:
        if keyword in user_input:
            result["injury_history"].append(keyword)
    
    return result
```

**学习检查点**:
- [ ] 理解Pydantic数据模型
- [ ] 成功测试了模型验证
- [ ] 实现了训练历史提取
- [ ] 实现了进步趋势分析

---

### Day 6-7: 周末复习 + 集成测试

#### Day 6: 系统集成测试

**任务1: 完整流程测试**
```python
from workflow import PowerliftingPlanningSystem
from utils.plan_formatter import TrainingPlanFormatter
import os
from dotenv import load_dotenv

load_dotenv()

system = PowerliftingPlanningSystem(
    api_key=os.getenv("OPENAI_API_KEY"),
    model="gpt-4"
)
system.initialize(use_rag=True)

print("=" * 60)
print("测试1: 基本训练计划生成")
print("=" * 60)

user_input = "我目前深蹲100kg 5x5，卧推70kg 5x5，硬拉120kg 5x5，体重75kg，训练1年"
user_goal = "想在三个月内深蹲突破120kg"

result = system.create_training_plan(user_input, user_goal)
print(TrainingPlanFormatter.format_plan_for_display(result["final_plan"]))

print("\n" + "=" * 60)
print("测试2: 带反馈的动态调整")
print("=" * 60)

feedback = "本周训练完成度80%，深蹲感觉比较吃力，RPE 9，卧推和硬拉正常，RPE 7"
adjustment_result = system.adjust_training_plan(user_input, user_goal, feedback)

print(TrainingPlanFormatter.format_adjustment(adjustment_result["adjustment_result"]))
```

**任务2: 性能测试**
```python
import time

start_time = time.time()
result = system.create_training_plan(user_input, user_goal)
end_time = time.time()

duration = end_time - start_time
print(f"\n系统响应时间: {duration:.2f}秒")

if duration < 30:
    print("✅ 性能良好")
elif duration < 60:
    print("⚠️  性能一般，建议优化")
else:
    print("❌ 性能较差，需要优化")
```

#### Day 7: 面试准备

**任务1: 准备项目介绍**
```python
project_introduction = """
项目名称：基于RAG和多Agent架构的智能力量举训练规划系统

开发时间：2025年3月

技术栈：Python, LangChain, LangGraph, OpenAI GPT-4, FAISS, Pydantic

项目概述：
我独立设计和开发了一个基于RAG和多Agent协作的智能力量举训练规划系统。
该系统采用5个专业Agent协作，结合3个RAG知识库，能够根据用户的训练数据、
当前状态和目标，自动生成并动态调整周期化训练计划。

核心功能：
1. 多Agent协作系统 - 设计并实现了5个专业Agent，通过LangGraph进行智能编排
2. RAG知识库 - 构建了3个专业知识库，使用FAISS实现高效检索
3. 工作流编排 - 使用LangGraph实现状态管理和智能调度
4. 动态调整机制 - 基于用户反馈自动优化训练计划

技术亮点：
- 提示词工程 - 精心设计结构化输出格式
- 向量检索 - 实现完整的RAG流程
- 状态管理 - 使用TypedDict实现类型安全的状态传递
- 模块化设计 - 清晰的分层架构，便于扩展

个人贡献：
- 完成了从需求分析到系统部署的完整开发流程
- 实现了5个专业Agent和3个知识库
- 优化了数据提取和解析逻辑
- 添加了错误处理和性能优化
- 编写了详细的开发文档和使用指南
"""

print(project_introduction)
```

**任务2: 模拟面试问答**
```python
interview_questions = [
    "请介绍一下你的项目",
    "为什么选择RAG架构",
    "多Agent系统有什么优势",
    "如何保证Agent输出的一致性"
]

print("=" * 60)
print("面试问答练习")
print("=" * 60)

for i, question in enumerate(interview_questions, 1):
    print(f"\nQ{i}: {question}")
    print("A: ", end="")
    input("按回车查看参考答案...")
```

**第1周学习检查点**:
- [ ] 系统能正常运行
- [ ] 理解所有核心模块
- [ ] 实现了4个改进功能
- [ ] 通过了集成测试
- [ ] 准备了面试材料
