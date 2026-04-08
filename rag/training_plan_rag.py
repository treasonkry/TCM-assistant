from typing import List, Dict, Any
from langchain_core.documents import Document
from .base_rag import BaseRAG
from config.settings import settings

class TrainingPlanTemplateRAG(BaseRAG):
    def __init__(self, use_ollama: bool = False):
        super().__init__("训练计划模板", use_ollama=use_ollama)
    
    def load_documents(self) -> List[Document]:
        knowledge_path = f"{settings.KNOWLEDGE_BASE_PATH}/training_plans"
        return self.load_documents_from_directory(knowledge_path)
    
    def build_knowledge_base(self):
        raw_documents = self.load_documents()
        split_documents = self.split_documents(raw_documents)
        self.create_vector_store(split_documents)
    
    def get_templates_by_level(self, training_level: str) -> List[Document]:
        query = f"{training_level}训练计划 力量举"
        return self.search(query, k=3)
    
    def get_template_by_goal(self, goal: str) -> List[Document]:
        goal_keywords = {
            "力量": ["力量", "力量举", "1RM"],
            "肌肉": ["肌肉", "增肌", "容量"],
            "专项": ["专项", "深蹲", "卧推", "硬拉"]
        }
        
        keywords = goal_keywords.get(goal, [])
        if not keywords:
            return self.search(goal, k=3)
        
        all_docs = []
        for keyword in keywords:
            docs = self.search(keyword, k=2)
            all_docs.extend(docs)
        
        return all_docs[:5]
