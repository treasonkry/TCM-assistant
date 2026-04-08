from typing import List, Dict, Any
from langchain_core.documents import Document
from .base_rag import BaseRAG
from config.settings import settings

class PeriodizationTheoryRAG(BaseRAG):
    def __init__(self, use_ollama: bool = False):
        super().__init__("周期化理论", use_ollama=use_ollama)
    
    def load_documents(self) -> List[Document]:
        knowledge_path = f"{settings.KNOWLEDGE_BASE_PATH}/periodization"
        return self.load_documents_from_directory(knowledge_path)
    
    def build_knowledge_base(self):
        raw_documents = self.load_documents()
        split_documents = self.split_documents(raw_documents)
        self.create_vector_store(split_documents)
    
    def get_theory_by_level(self, training_level: str) -> List[Document]:
        level_keywords = {
            "新手": ["线性周期化", "基础理论"],
            "中级": ["线性周期化", "波动周期化"],
            "高级": ["波动周期化", "疲劳管理"]
        }
        
        keywords = level_keywords.get(training_level, [])
        if not keywords:
            return []
        
        all_docs = []
        for keyword in keywords:
            docs = self.search(keyword, k=2)
            all_docs.extend(docs)
        
        return all_docs[:5]
