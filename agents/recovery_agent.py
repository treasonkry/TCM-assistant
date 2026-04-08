from typing import Dict, Any, Optional
from .base_agent import BaseAgent
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

class RecoveryAgent(BaseAgent):
    def __init__(self, llm: Optional[ChatOpenAI] = None):
        super().__init__("康复恢复专家", llm)
        self.build_prompt()
        self.build_chain()
    
    def build_prompt(self) -> ChatPromptTemplate:
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", """你是一位专业的康复恢复专家，负责评估用户的疲劳度和恢复状况。

你的任务是：
1. 分析用户的训练频率、强度和容量
2. 评估疲劳积累情况和过度训练风险
3. 提供恢复建议（休息、饮食、睡眠、主动恢复）
4. 预警潜在的过度训练或伤病风险

请按照以下格式输出：
- 疲劳度评估：
  - 当前疲劳等级：[低/中/高]
  - 疲劳类型：[神经疲劳/肌肉疲劳/系统性疲劳]
  - 累积疲劳分析：[分析内容]
- 过度训练风险评估：
  - 风险等级：[低/中/高]
  - 风险因素：[具体风险点]
  - 预警信号：[需要关注的指标]
- 恢复建议：
  - 休息安排：[休息天数和方式]
  - 饮食建议：[营养补充建议]
  - 睡眠建议：[睡眠时长和质量要求]
  - 主动恢复：[推荐的活动方式]
- 监控指标：
  - 需要关注的指标：[心率、RPE、睡眠质量等]
  - 记录建议：[如何记录和评估]"""),
            ("user", "用户评估：\n{assessment}\n\n训练计划：\n{training_plan}\n\n历史训练数据：\n{history_data}")
        ])
        return self.prompt_template
    
    def build_chain(self):
        from langchain_core.output_parsers import StrOutputParser
        self.chain = self.prompt_template | self.llm | StrOutputParser()
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        assessment = input_data.get("assessment", "")
        training_plan = input_data.get("training_plan", "")
        history_data = input_data.get("history_data", "")
        
        recovery_result = self.chain.invoke({
            "assessment": assessment,
            "training_plan": training_plan,
            "history_data": history_data
        })
        
        return {
            "agent_name": self.name,
            "recovery_plan": recovery_result,
            "fatigue_analysis": self._parse_recovery_plan(recovery_result)
        }
    
    def _parse_recovery_plan(self, recovery_text: str) -> Dict[str, Any]:
        return {
            "raw_plan": recovery_text,
            "fatigue_level": self._extract_field(recovery_text, "当前疲劳等级"),
            "fatigue_type": self._extract_field(recovery_text, "疲劳类型"),
            "overtraining_risk": self._extract_field(recovery_text, "风险等级"),
            "rest_recommendation": self._extract_section(recovery_text, "休息安排"),
            "nutrition_advice": self._extract_section(recovery_text, "饮食建议"),
            "sleep_advice": self._extract_section(recovery_text, "睡眠建议"),
            "active_recovery": self._extract_section(recovery_text, "主动恢复")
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
                    if not any(kw in line for kw in ["休息安排", "饮食建议", "睡眠建议", "主动恢复", "监控指标"]):
                        break
        return '\n'.join(section_lines)
    
    def _extract_field(self, text: str, field_name: str) -> str:
        lines = text.split('\n')
        for line in lines:
            if field_name in line:
                return line.split('：', 1)[1].strip() if '：' in line else line.split(':', 1)[1].strip()
        return "未提取到信息"
