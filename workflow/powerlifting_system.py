from typing import Dict, Any, Optional
from agents import (
    AssessmentAgent,
    PeriodizationAgent,
    SpecialistCoachAgent,
    RecoveryAgent,
    DynamicAdjustmentAgent
)
from rag import RAGManager
from workflow.powerlifting_workflow import PowerliftingWorkflow
from utils.llm_factory import LLMFactory

class PowerliftingPlanningSystem:
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-4", use_ollama: bool = False):
        self.use_ollama = use_ollama
        self.llm = LLMFactory.create_llm(use_ollama=use_ollama)
        self.rag_manager = RAGManager(use_ollama=use_ollama)
        self.agents = {}
        self.workflow = None
        self.is_initialized = False
    
    def initialize(self, use_rag: bool = True):
        if use_rag:
            self.rag_manager.initialize_all()
        
        self._initialize_agents()
        self._initialize_workflow()
        self.is_initialized = True
    
    def _initialize_agents(self):
        self.agents = {
            "assessment": AssessmentAgent(llm=self.llm),
            "periodization": PeriodizationAgent(llm=self.llm),
            "深蹲_coach": SpecialistCoachAgent("深蹲", llm=self.llm),
            "卧推_coach": SpecialistCoachAgent("卧推", llm=self.llm),
            "硬拉_coach": SpecialistCoachAgent("硬拉", llm=self.llm),
            "recovery": RecoveryAgent(llm=self.llm),
            "dynamic_adjustment": DynamicAdjustmentAgent(llm=self.llm)
        }
    
    def _initialize_workflow(self):
        self.workflow = PowerliftingWorkflow(self.agents)
    
    def create_training_plan(self, user_input: str, user_goal: str) -> Dict[str, Any]:
        if not self.is_initialized:
            raise ValueError("System not initialized. Call initialize() first.")
        
        result = self.workflow.run(user_input, user_goal)
        return result
    
    def adjust_training_plan(self, user_input: str, user_goal: str, feedback: str) -> Dict[str, Any]:
        if not self.is_initialized:
            raise ValueError("System not initialized. Call initialize() first.")
        
        result = self.workflow.run(user_input, user_goal, feedback)
        return result
    
    def get_knowledge(self, query: str) -> Dict[str, Any]:
        if not self.is_initialized:
            raise ValueError("System not initialized. Call initialize() first.")
        
        return self.rag_manager.search_all_knowledge(query)
    
    def get_periodization_theory(self, training_level: str) -> list:
        if not self.is_initialized:
            raise ValueError("System not initialized. Call initialize() first.")
        
        return self.rag_manager.get_periodization_theory(training_level)
    
    def get_exercise_technique(self, exercise: str) -> Dict[str, list]:
        if not self.is_initialized:
            raise ValueError("System not initialized. Call initialize() first.")
        
        return self.rag_manager.get_exercise_technique(exercise)
    
    def save_vector_stores(self, path: str):
        if not self.is_initialized:
            raise ValueError("System not initialized. Call initialize() first.")
        
        self.rag_manager.save_all_vector_stores(path)
    
    def load_vector_stores(self, path: str):
        self.rag_manager.load_all_vector_stores(path)
        self._initialize_agents()
        self._initialize_workflow()
        self.is_initialized = True
