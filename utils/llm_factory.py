from typing import Optional
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_ollama import OllamaEmbeddings
from langchain_openai import OpenAIEmbeddings
from config.settings import settings

class LLMFactory:
    @staticmethod
    def create_llm(use_ollama: bool = False) -> ChatOpenAI | ChatOllama:
        if use_ollama:
            return ChatOllama(
                base_url=settings.OLLAMA_BASE_URL,
                model=settings.OLLAMA_MODEL,
                temperature=settings.OLLAMA_TEMPERATURE,
                num_predict=settings.OLLAMA_MAX_TOKENS
            )
        else:
            return ChatOpenAI(
                api_key=settings.OPENAI_API_KEY,
                model=settings.OPENAI_MODEL,
                temperature=settings.OPENAI_TEMPERATURE,
                max_tokens=settings.OPENAI_MAX_TOKENS
            )
    
    @staticmethod
    def create_embeddings(use_ollama: bool = False) -> OpenAIEmbeddings | OllamaEmbeddings:
        if use_ollama:
            return OllamaEmbeddings(
                base_url=settings.OLLAMA_BASE_URL,
                model=settings.OLLAMA_EMBEDDING_MODEL
            )
        else:
            return OpenAIEmbeddings(
                api_key=settings.OPENAI_API_KEY
            )
