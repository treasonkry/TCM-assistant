from typing import Dict, Any, Optional
from .base_agent import BaseAgent
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

class AssessmentAgent(BaseAgent):
    def __init__(self, llm: Optional[ChatOpenAI] = None):
        super().__init__("评估师", llm)
        self.build_prompt()
        self.build_chain()
    
    def build_prompt(self) -> ChatPromptTemplate:
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", """你是一位专业的力量举训练评估师，负责分析用户的当前训练水平和状态。

你的任务是：
1. 分析用户输入的训练数据（深蹲、卧推、硬拉的重量、次数、组数）
2. 评估用户的训练水平（新手/中级/高级）
3. 识别用户的伤病情况或限制因素
4. 提供详细的用户画像分析

请按照以下格式输出：
- 训练水平：[新手/中级/高级]
- 当前能力评估：
  - 深蹲：[评估结果]
  - 卧推：[评估结果]
  - 硬拉：[评估结果]
- 优势分析：[用户的优势]
- 改进空间：[需要改进的方面]
- 风险评估：[潜在的伤病风险或注意事项]
- 训练年限推断：[推断的训练年限]"""),
            ("user", "{user_input}")
        ])
        return self.prompt_template
    
    def build_chain(self):
        from langchain_core.output_parsers import StrOutputParser
        self.chain = self.prompt_template | self.llm | StrOutputParser()
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        user_input = input_data.get("user_input", "")
        assessment_result = self.chain.invoke({"user_input": user_input})
        
        return {
            "agent_name": self.name,
            "assessment": assessment_result,
            "user_profile": self._parse_assessment(assessment_result)
        }
    
    def _parse_assessment(self, assessment_text: str) -> Dict[str, Any]:
        return {
            "raw_assessment": assessment_text,
            "training_level": self._extract_field(assessment_text, "训练水平"),
            "squat_assessment": self._extract_field(assessment_text, "深蹲"),
            "bench_assessment": self._extract_field(assessment_text, "卧推"),
            "deadlift_assessment": self._extract_field(assessment_text, "硬拉")
        }
    
    def _extract_field(self, text: str, field_name: str) -> str:
        lines = text.split('\n')
        for line in lines:
            if field_name in line:
                return line.split('：', 1)[1].strip() if '：' in line else line.split(':', 1)[1].strip()
        return "未提取到信息"
