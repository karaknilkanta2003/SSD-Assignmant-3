"""
Semantic Similarity Analysis Module
Implements code embeddings using sentence transformers for semantic understanding
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Dict, List
from sklearn.metrics.pairwise import cosine_similarity


class SemanticSimilarity:
    """Computes semantic similarity using embeddings"""
    
    def __init__(self):
        self.model = None
        self.use_transformers = False  # Default to False
        
        try:
            from sentence_transformers import SentenceTransformer
            # Use a lightweight model suitable for code
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
            self.use_transformers = True
            print("Loaded SentenceTransformer model for semantic analysis")
        except (ImportError, OSError, Exception) as e:
            print(f"Warning: sentence-transformers not available ({type(e).__name__}), using fallback TF-IDF method")
            self.use_transformers = False
    
    def chunk_code(self, code: str, max_length: int = 500) -> List[str]:
        """Split code into chunks for embedding"""
        lines = code.split('\n')
        chunks = []
        current_chunk = []
        current_length = 0
        
        for line in lines:
            line_length = len(line)
            if current_length + line_length > max_length and current_chunk:
                chunks.append('\n'.join(current_chunk))
                current_chunk = []
                current_length = 0
            
            current_chunk.append(line)
            current_length += line_length
        
        if current_chunk:
            chunks.append('\n'.join(current_chunk))
        
        return chunks
    
    def extract_meaningful_code(self, files_dict: Dict[str, str]) -> str:
        """Extract and combine meaningful code sections"""
        combined = []
        
        for file_path, content in sorted(files_dict.items()):
            # Skip very small files
            if len(content.strip()) < 50:
                continue
            
            # Take first N characters from each file to avoid memory issues
            max_chars = 2000
            if len(content) > max_chars:
                content = content[:max_chars]
            
            combined.append(content)
        
        return '\n\n'.join(combined)
    
    def compute_embeddings(self, texts: List[str]) -> np.ndarray:
        """Compute embeddings for texts"""
        if self.use_transformers and self.model:
            # Use sentence transformers
            embeddings = self.model.encode(texts, show_progress_bar=False)
            return embeddings
        else:
            # Fallback: simple character-level vectorization
            from sklearn.feature_extraction.text import TfidfVectorizer
            vectorizer = TfidfVectorizer(
                analyzer='char',
                ngram_range=(3, 5),
                max_features=500
            )
            embeddings = vectorizer.fit_transform(texts).toarray()
            return embeddings
    
    def compute_similarity(self, project1_data: Dict, project2_data: Dict) -> float:
        """Compute semantic similarity between two projects"""
        # Extract meaningful code
        code1 = self.extract_meaningful_code(project1_data.get('files', {}))
        code2 = self.extract_meaningful_code(project2_data.get('files', {}))
        
        if not code1 or not code2:
            return 0.0
        
        # Chunk the code if too long
        chunks1 = self.chunk_code(code1, max_length=1000)
        chunks2 = self.chunk_code(code2, max_length=1000)
        
        # Limit number of chunks to avoid memory issues
        max_chunks = 10
        chunks1 = chunks1[:max_chunks]
        chunks2 = chunks2[:max_chunks]
        
        # Compute embeddings
        all_chunks = chunks1 + chunks2
        embeddings = self.compute_embeddings(all_chunks)
        
        # Split embeddings
        n1 = len(chunks1)
        emb1 = embeddings[:n1]
        emb2 = embeddings[n1:]
        
        if len(emb1) == 0 or len(emb2) == 0:
            return 0.0
        
        # Compute average embedding for each project
        avg_emb1 = np.mean(emb1, axis=0).reshape(1, -1)
        avg_emb2 = np.mean(emb2, axis=0).reshape(1, -1)
        
        # Compute cosine similarity
        similarity = cosine_similarity(avg_emb1, avg_emb2)[0, 0]
        
        # Normalize to [0, 1]
        similarity = (similarity + 1) / 2
        
        return float(similarity)
    
    def compute_pairwise_similarity(self,
                                   project_folders: List[Path],
                                   preprocessed_data: Dict) -> List[Dict]:
        """Compute pairwise semantic similarity"""
        results = []
        n = len(project_folders)
        
        print(f"Computing semantic similarity for {n} projects...")
        
        for i in range(n):
            for j in range(i, n):
                proj1_name = project_folders[i].name
                proj2_name = project_folders[j].name
                
                if proj1_name not in preprocessed_data or proj2_name not in preprocessed_data:
                    continue
                
                proj1_data = preprocessed_data[proj1_name]
                proj2_data = preprocessed_data[proj2_name]
                
                similarity = self.compute_similarity(proj1_data, proj2_data)
                
                results.append({
                    'project1': proj1_name,
                    'project2': proj2_name,
                    'semantic_similarity': similarity
                })
                
                if i % 5 == 0 and j == i:
                    print(f"  Processed {i+1}/{n} projects...")
        
        return results
    
    def create_similarity_matrix(self, results: List[Dict]) -> pd.DataFrame:
        """Create NxN similarity matrix"""
        projects = sorted(set(
            [r['project1'] for r in results] +
            [r['project2'] for r in results]
        ))
        
        n = len(projects)
        matrix = np.zeros((n, n))
        
        for result in results:
            i = projects.index(result['project1'])
            j = projects.index(result['project2'])
            
            sim = result['semantic_similarity']
            matrix[i, j] = sim
            matrix[j, i] = sim
        
        df = pd.DataFrame(matrix, index=projects, columns=projects)
        return df


if __name__ == '__main__':
    # Test semantic similarity
    analyzer = SemanticSimilarity()
    
    code1 = """
    function calculateSum(a, b) {
        return a + b;
    }
    """
    
    code2 = """
    function addNumbers(x, y) {
        return x + y;
    }
    """
    
    embeddings = analyzer.compute_embeddings([code1, code2])
    sim = cosine_similarity(embeddings[0].reshape(1, -1), 
                           embeddings[1].reshape(1, -1))[0, 0]
    print(f"Semantic similarity: {sim:.3f}")
