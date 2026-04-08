from typing import Dict, Any, Optional
from abc import ABC, abstractmethod
from langchain_core.messages import BaseMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI

class BaseAgent(ABC):
    def __init__(self, name: str, llm: Optional[ChatOpenAI] = None):
        self.name = name
        self.llm = llm or ChatOpenAI(temperature=0.7)
        self.prompt_template = None
        self.chain = None
    
    @abstractmethod
    def build_prompt(self) -> ChatPromptTemplate:
        pass
    
    @abstractmethod
    def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        pass
    
    def invoke(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        return self.process(input_data)
    
    def __repr__(self):
        return f"{self.__class__.__name__}(name='{self.name}')"
