from typing import List, Dict, Any
from langchain_core.documents import Document
from .base_rag import BaseRAG
from config.settings import settings

class TechniqueKnowledgeRAG(BaseRAG):
    def __init__(self, use_ollama: bool = False):
        super().__init__("动作技术库", use_ollama=use_ollama)
    
    def load_documents(self) -> List[Document]:
        knowledge_path = f"{settings.KNOWLEDGE_BASE_PATH}/techniques"
        return self.load_documents_from_directory(knowledge_path)
    
    def build_knowledge_base(self):
        raw_documents = self.load_documents()
        split_documents = self.split_documents(raw_documents)
        self.create_vector_store(split_documents)
    
    def get_technique_by_exercise(self, exercise: str) -> List[Document]:
        query = f"{exercise}技术要点 技术细节"
        return self.search(query, k=3)
    
    def get_common_errors(self, exercise: str) -> List[Document]:
        query = f"{exercise}常见错误 技术问题"
        return self.search(query, k=2)
    
    def get_injury_prevention(self, exercise: str) -> List[Document]:
        query = f"{exercise}伤病预防 康复"
        return self.search(query, k=2)
    
    def get_assistance_exercises(self, exercise: str) -> List[Document]:
        query = f"{exercise}辅助训练 辅助动作"
        return self.search(query, k=3)
