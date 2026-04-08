from typing import List, Dict, Any, Optional
from abc import ABC, abstractmethod
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from utils.llm_factory import LLMFactory
import os
import re

class BaseRAG(ABC):
    def __init__(self, knowledge_base_name: str, use_ollama: bool = False):
        self.knowledge_base_name = knowledge_base_name
        self.documents: List[Document] = []
        self.vector_store: Optional[FAISS] = None
        self.embeddings = LLMFactory.create_embeddings(use_ollama=use_ollama)
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len
        )
    
    @abstractmethod
    def load_documents(self) -> List[Document]:
        pass
    
    @abstractmethod
    def build_knowledge_base(self):
        pass
    
    def split_documents(self, documents: List[Document]) -> List[Document]:
        return self.text_splitter.split_documents(documents)
    
    def create_vector_store(self, documents: List[Document]):
        self.vector_store = FAISS.from_documents(documents, self.embeddings)
    
    def search(self, query: str, k: int = 4) -> List[Document]:
        if self.vector_store is None:
            raise ValueError("Vector store not initialized. Call build_knowledge_base() first.")
        return self.vector_store.similarity_search(query, k=k)
    
    def search_with_score(self, query: str, k: int = 4) -> List[tuple]:
        if self.vector_store is None:
            raise ValueError("Vector store not initialized. Call build_knowledge_base() first.")
        return self.vector_store.similarity_search_with_score(query, k=k)
    
    def add_documents(self, documents: List[Document]):
        if self.vector_store is None:
            self.create_vector_store(documents)
        else:
            self.vector_store.add_documents(documents)
    
    def save_vector_store(self, path: str):
        if self.vector_store is None:
            raise ValueError("No vector store to save.")
        self.vector_store.save_local(path)
    
    def load_vector_store(self, path: str):
        self.vector_store = FAISS.load_local(path, self.embeddings, allow_dangerous_deserialization=True)
    
    def load_documents_from_directory(self, directory_path: str) -> List[Document]:
        documents = []
        
        if not os.path.exists(directory_path):
            print(f"Warning: Directory {directory_path} does not exist.")
            return documents
        
        for filename in os.listdir(directory_path):
            if filename.endswith('.md'):
                filepath = os.path.join(directory_path, filename)
                doc = self._parse_markdown_file(filepath)
                if doc:
                    documents.append(doc)
        
        return documents
    
    def _parse_markdown_file(self, filepath: str) -> Optional[Document]:
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            parts = content.split('---')
            if len(parts) >= 2:
                metadata_part = parts[0].strip()
                content_part = parts[1].strip()
                
                metadata = self._parse_metadata(metadata_part)
                metadata['source'] = os.path.basename(filepath)
                
                return Document(
                    page_content=content_part,
                    metadata=metadata
                )
            else:
                return Document(
                    page_content=content,
                    metadata={'source': os.path.basename(filepath)}
                )
        except Exception as e:
            print(f"Error parsing {filepath}: {str(e)}")
            return None
    
    def _parse_metadata(self, metadata_text: str) -> Dict[str, Any]:
        metadata = {}
        
        patterns = {
            r'tags:\s*\[(.*?)\]': 'tags',
            r'training_level:\s*(.*)': 'training_level',
            r'goal:\s*(.*)': 'goal',
            r'exercise:\s*"([^"]+)"': 'exercise',
            r'difficulty:\s*"([^"]+)"': 'difficulty',
            r'title:\s*(.+)': 'title'
        }
        
        for pattern, key in patterns.items():
            match = re.search(pattern, metadata_text, re.MULTILINE)
            if match:
                value = match.group(1).strip()
                
                if key == 'tags':
                    try:
                        import ast
                        metadata[key] = ast.literal_eval(value)
                    except:
                        metadata[key] = [tag.strip() for tag in value.split(',')]
                elif key == 'training_level' and value.startswith('['):
                    try:
                        import ast
                        metadata[key] = ast.literal_eval(value)
                    except:
                        metadata[key] = value
                elif key == 'goal' and value.startswith('['):
                    try:
                        import ast
                        metadata[key] = ast.literal_eval(value)
                    except:
                        metadata[key] = value
                else:
                    metadata[key] = value
        
        return metadata
