from typing import Dict, Any, Optional
from .base_agent import BaseAgent
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

class PeriodizationAgent(BaseAgent):
    def __init__(self, llm: Optional[ChatOpenAI] = None):
        super().__init__("周期规划师", llm)
        self.build_prompt()
        self.build_chain()
    
    def build_prompt(self) -> ChatPromptTemplate:
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", """你是一位专业的力量举周期规划师，负责制定宏观训练周期。

你的任务是：
1. 根据用户评估结果和目标制定完整的周期化训练计划
2. 将训练周期分为：积累期、强度期、峰值期
3. 确定每个周期的时长、训练重点和强度安排
4. 输出详细的周计划框架

请按照以下格式输出：
- 总周期时长：[周数]
- 周期阶段划分：
  1. 积累期（X-Y周）：
     - 训练重点：[重点内容]
     - 强度范围：[RPE范围]
     - 容量安排：[组数、次数安排]
  2. 强度期（Y-Z周）：
     - 训练重点：[重点内容]
     - 强度范围：[RPE范围]
     - 容量安排：[组数、次数安排]
  3. 峰值期（Z-W周）：
     - 训练重点：[重点内容]
     - 强度范围：[RPE范围]
     - 容量安排：[组数、次数安排]
- 每周训练频率：[每周训练次数]
- 主项动作安排：[深蹲/卧推/硬拉的安排方式]
- 辅助动作建议：[辅助动作的类型和安排]"""),
            ("user", "用户评估结果：\n{assessment}\n\n用户目标：{goal}")
        ])
        return self.prompt_template
    
    def build_chain(self):
        from langchain_core.output_parsers import StrOutputParser
        self.chain = self.prompt_template | self.llm | StrOutputParser()
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        assessment = input_data.get("assessment", "")
        goal = input_data.get("goal", "")
        
        periodization_result = self.chain.invoke({
            "assessment": assessment,
            "goal": goal
        })
        
        return {
            "agent_name": self.name,
            "periodization_plan": periodization_result,
            "weekly_framework": self._parse_periodization(periodization_result)
        }
    
    def _parse_periodization(self, periodization_text: str) -> Dict[str, Any]:
        return {
            "raw_plan": periodization_text,
            "total_weeks": self._extract_field(periodization_text, "总周期时长"),
            "phases": self._extract_phases(periodization_text),
            "weekly_frequency": self._extract_field(periodization_text, "每周训练频率")
        }
    
    def _extract_phases(self, text: str) -> list:
        phases = []
        phase_keywords = ["积累期", "强度期", "峰值期"]
        for keyword in phase_keywords:
            if keyword in text:
                phases.append({
                    "phase_type": keyword,
                    "content": self._extract_section(text, keyword)
                })
        return phases
    
    def _extract_section(self, text: str, keyword: str) -> str:
        lines = text.split('\n')
        section_lines = []
        in_section = False
        for line in lines:
            if keyword in line:
                in_section = True
            if in_section:
                section_lines.append(line)
                if line.strip() and not any(kw in line for kw in ["积累期", "强度期", "峰值期"] if kw != keyword):
                    if section_lines[-1].strip().startswith("-") and len(section_lines) > 1:
                        break
        return '\n'.join(section_lines)
    
    def _extract_field(self, text: str, field_name: str) -> str:
        lines = text.split('\n')
        for line in lines:
            if field_name in line:
                return line.split('：', 1)[1].strip() if '：' in line else line.split(':', 1)[1].strip()
        return "未提取到信息"
