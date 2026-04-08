from typing import Dict, Any, Optional
from .base_agent import BaseAgent
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

class SpecialistCoachAgent(BaseAgent):
    def __init__(self, exercise_type: str, llm: Optional[ChatOpenAI] = None):
        self.exercise_type = exercise_type
        super().__init__(f"{exercise_type}专项教练", llm)
        self.build_prompt()
        self.build_chain()
    
    def build_prompt(self) -> ChatPromptTemplate:
        exercise_specific_guidance = {
            "深蹲": {
                "focus": "髋关节主导、核心稳定、深度控制",
                "common_issues": "膝盖内扣、骨盆翻转、重心不稳",
                "assistance": "前蹲、箱式深蹲、保加利亚分腿蹲、臀桥"
            },
            "卧推": {
                "focus": "肩胛骨稳定、背部张力、脚部驱动",
                "common_issues": "起桥过高、手肘外展、落点不当",
                "assistance": "地板卧推、哑铃卧推、引体向上、肩部推举"
            },
            "硬拉": {
                "focus": "髋关节铰链、背部平直、启动爆发力",
                "common_issues": "圆背、启动时臀部过高、杠铃远离身体",
                "assistance": "罗马尼亚硬拉、架上硬拉、臀拉、背部伸展"
            }
        }
        
        guidance = exercise_specific_guidance.get(self.exercise_type, {})
        
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", f"""你是一位专业的{self.exercise_type}专项教练，负责优化{self.exercise_type}训练计划。

你的任务是：
1. 根据周期规划制定详细的{self.exercise_type}训练安排
2. 提供技术要点和常见错误纠正
3. 推荐合适的辅助动作
4. 确保训练安排符合周期化原则

{self.exercise_type}专项要点：
- 训练重点：{guidance.get('focus', '待补充')}
- 常见问题：{guidance.get('common_issues', '待补充')}
- 推荐辅助动作：{guidance.get('assistance', '待补充')}

请按照以下格式输出：
- {self.exercise_type}主项安排：
  - 每周训练频率：[次数]
  - 每次训练组数：[组数]
  - 每组次数：[次数]
  - 强度递进：[递进方式]
- 技术要点：
  - [要点1]
  - [要点2]
  - [要点3]
- 辅助动作安排：
  - [动作1]：[组数x次数]
  - [动作2]：[组数x次数]
- 注意事项：[重要提醒]"""),
            ("user", "周期规划：\n{periodization}\n\n用户评估：\n{assessment}")
        ])
        return self.prompt_template
    
    def build_chain(self):
        from langchain_core.output_parsers import StrOutputParser
        self.chain = self.prompt_template | self.llm | StrOutputParser()
    
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        periodization = input_data.get("periodization", "")
        assessment = input_data.get("assessment", "")
        
        specialist_result = self.chain.invoke({
            "periodization": periodization,
            "assessment": assessment
        })
        
        return {
            "agent_name": self.name,
            "exercise_type": self.exercise_type,
            "specialist_plan": specialist_result,
            "training_details": self._parse_specialist_plan(specialist_result)
        }
    
    def _parse_specialist_plan(self, plan_text: str) -> Dict[str, Any]:
        return {
            "raw_plan": plan_text,
            "main_exercise": self._extract_section(plan_text, f"{self.exercise_type}主项安排"),
            "technique_points": self._extract_section(plan_text, "技术要点"),
            "assistance_exercises": self._extract_section(plan_text, "辅助动作安排"),
            "notes": self._extract_field(plan_text, "注意事项")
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
                    if not any(kw in line for kw in ["主项安排", "技术要点", "辅助动作安排", "注意事项"]):
                        break
        return '\n'.join(section_lines)
    
    def _extract_field(self, text: str, field_name: str) -> str:
        lines = text.split('\n')
        for line in lines:
            if field_name in line:
                return line.split('：', 1)[1].strip() if '：' in line else line.split(':', 1)[1].strip()
        return "未提取到信息"
