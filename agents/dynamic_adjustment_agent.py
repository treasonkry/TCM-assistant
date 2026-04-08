from typing import Dict, Any, Optional
from .base_agent import BaseAgent
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

class DynamicAdjustmentAgent(BaseAgent):
    def __init__(self, llm: Optional[ChatOpenAI] = None):
        super().__init__("动态调整师", llm)
        self.build_prompt()
        self.build_chain()
    
    def build_prompt(self) -> ChatPromptTemplate:
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", """你是一位专业的动态调整师，负责根据用户训练反馈调整后续训练计划。

你的任务是：
1. 分析用户的训练反馈（RPE、RIR、实际完成情况）
2. 评估当前计划的适用性和效果
3. 根据反馈调整下周的训练重量和容量
4. 识别需要调整的训练安排或技术问题

请按照以下格式输出：
- 训练效果评估：
  - 完成度：[高/中/低]
  - 强度适配度：[偏高/适中/偏低]
  - 容量适配度：[偏高/适中/偏低]
- 调整建议：
  - 深蹲调整：
    - 重量调整：[增加/减少/保持] [具体数值]
    - 容量调整：[增加/减少/保持] [组数/次数]
    - 技术建议：[需要改进的技术点]
  - 卧推调整：
    - 重量调整：[增加/减少/保持] [具体数值]
    - 容量调整：[增加/减少/保持] [组数/次数]
    - 技术建议：[需要改进的技术点]
  - 硬拉调整：
    - 重量调整：[增加/减少/保持] [具体数值]
    - 容量调整：[增加/减少/保持] [组数/次数]
    - 技术建议：[需要改进的技术点]
- 下周计划调整：
  - 训练频率：[是否需要调整]
  - 训练重点：[重点调整方向]
  - 特别注意：[需要特别关注的方面]"""),
            ("user", "当前训练计划：\n{current_plan}\n\n训练反馈：\n{feedback}\n\n历史数据：\n{history_data}")
        ])
        return self.prompt_template
    
    def build_chain(self):
        from langchain_core.output_parsers import StrOutputParser
        self.chain = self.prompt_template | self.llm | StrOutputParser()
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        current_plan = input_data.get("current_plan", "")
        feedback = input_data.get("feedback", "")
        history_data = input_data.get("history_data", "")
        
        adjustment_result = self.chain.invoke({
            "current_plan": current_plan,
            "feedback": feedback,
            "history_data": history_data
        })
        
        return {
            "agent_name": self.name,
            "adjustment_plan": adjustment_result,
            "next_week_adjustments": self._parse_adjustment_plan(adjustment_result)
        }
    
    def _parse_adjustment_plan(self, adjustment_text: str) -> Dict[str, Any]:
        return {
            "raw_plan": adjustment_text,
            "completion_rate": self._extract_field(adjustment_text, "完成度"),
            "intensity_fit": self._extract_field(adjustment_text, "强度适配度"),
            "volume_fit": self._extract_field(adjustment_text, "容量适配度"),
            "squat_adjustment": self._extract_section(adjustment_text, "深蹲调整"),
            "bench_adjustment": self._extract_section(adjustment_text, "卧推调整"),
            "deadlift_adjustment": self._extract_section(adjustment_text, "硬拉调整"),
            "next_week_plan": self._extract_section(adjustment_text, "下周计划调整")
        }
    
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
                    if not any(kw in line for kw in ["深蹲调整", "卧推调整", "硬拉调整", "下周计划调整"]):
                        break
        return '\n'.join(section_lines)
    
    def _extract_field(self, text: str, field_name: str) -> str:
        lines = text.split('\n')
        for line in lines:
            if field_name in line:
                return line.split('：', 1)[1].strip() if '：' in line else line.split(':', 1)[1].strip()
        return "未提取到信息"
