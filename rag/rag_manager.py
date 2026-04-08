from typing import Dict, List, Any, Optional
from .periodization_rag import PeriodizationTheoryRAG
from .training_plan_rag import TrainingPlanTemplateRAG
from .technique_rag import TechniqueKnowledgeRAG

class RAGManager:
    def __init__(self, use_ollama: bool = False):
        self.use_ollama = use_ollama
        self.periodization_rag = PeriodizationTheoryRAG(use_ollama=use_ollama)
        self.training_plan_rag = TrainingPlanTemplateRAG(use_ollama=use_ollama)
        self.technique_rag = TechniqueKnowledgeRAG(use_ollama=use_ollama)
        self.is_initialized = False
    
    def initialize_all(self):
        self.periodization_rag.build_knowledge_base()
        self.training_plan_rag.build_knowledge_base()
        self.technique_rag.build_knowledge_base()
        self.is_initialized = True
    
    def get_periodization_theory(self, training_level: str) -> List[str]:
        if not self.is_initialized:
            raise ValueError("RAG not initialized. Call initialize_all() first.")
        
        docs = self.periodization_rag.get_theory_by_level(training_level)
        return [doc.page_content for doc in docs]
    
    def get_training_templates(self, training_level: str, goal: str = "力量") -> List[str]:
        if not self.is_initialized:
            raise ValueError("RAG not initialized. Call initialize_all() first.")
        
        level_docs = self.training_plan_rag.get_templates_by_level(training_level)
        goal_docs = self.training_plan_rag.get_template_by_goal(goal)
        
        all_docs = level_docs + goal_docs
        return [doc.page_content for doc in all_docs]
    
    def get_exercise_technique(self, exercise: str) -> Dict[str, List[str]]:
        if not self.is_initialized:
            raise ValueError("RAG not initialized. Call initialize_all() first.")
        
        technique_docs = self.technique_rag.get_technique_by_exercise(exercise)
        error_docs = self.technique_rag.get_common_errors(exercise)
        injury_docs = self.technique_rag.get_injury_prevention(exercise)
        assistance_docs = self.technique_rag.get_assistance_exercises(exercise)
        
        return {
            "technique": [doc.page_content for doc in technique_docs],
            "common_errors": [doc.page_content for doc in error_docs],
            "injury_prevention": [doc.page_content for doc in injury_docs],
            "assistance_exercises": [doc.page_content for doc in assistance_docs]
        }
    
    def search_all_knowledge(self, query: str, k: int = 4) -> Dict[str, List[str]]:
        if not self.is_initialized:
            raise ValueError("RAG not initialized. Call initialize_all() first.")
        
        periodization_docs = self.periodization_rag.search(query, k=k)
        training_docs = self.training_plan_rag.search(query, k=k)
        technique_docs = self.technique_rag.search(query, k=k)
        
        return {
            "periodization_theory": [doc.page_content for doc in periodization_docs],
            "training_templates": [doc.page_content for doc in training_docs],
            "technique_knowledge": [doc.page_content for doc in technique_docs]
        }
    
    def save_all_vector_stores(self, base_path: str):
        if not self.is_initialized:
            raise ValueError("RAG not initialized. Call initialize_all() first.")
        
        import os
        os.makedirs(base_path, exist_ok=True)
        
        self.periodization_rag.save_vector_store(f"{base_path}/periodization")
        self.training_plan_rag.save_vector_store(f"{base_path}/training_plans")
        self.technique_rag.save_vector_store(f"{base_path}/technique")
    
    def load_all_vector_stores(self, base_path: str):
        self.periodization_rag.load_vector_store(f"{base_path}/periodization")
        self.training_plan_rag.load_vector_store(f"{base_path}/training_plans")
        self.technique_rag.load_vector_store(f"{base_path}/technique")
        self.is_initialized = True
