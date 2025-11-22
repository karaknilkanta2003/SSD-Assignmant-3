"""
Textual Similarity Analysis Module
Implements line-level and token-level similarity using difflib, Levenshtein, TF-IDF
"""

import difflib
import pandas as pd
import numpy as np
from pathlib import Path
from typing import Dict, List, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class TextualSimilarity:
    """Computes textual similarity between code files"""
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            analyzer='char',
            ngram_range=(2, 4),
            max_features=5000
        )
    
    def sequence_matcher_similarity(self, text1: str, text2: str) -> float:
        """Compute similarity using difflib SequenceMatcher"""
        return difflib.SequenceMatcher(None, text1, text2).ratio()
    
    def levenshtein_similarity(self, text1: str, text2: str) -> float:
        """Compute Levenshtein distance-based similarity"""
        # Simple implementation for small texts
        if len(text1) == 0 and len(text2) == 0:
            return 1.0
        if len(text1) == 0 or len(text2) == 0:
            return 0.0
        
        # Use difflib for efficiency
        return self.sequence_matcher_similarity(text1, text2)
    
    def tfidf_similarity(self, texts: List[str]) -> np.ndarray:
        """Compute TF-IDF based cosine similarity"""
        if len(texts) < 2:
            return np.array([[1.0]])
        
        try:
            tfidf_matrix = self.vectorizer.fit_transform(texts)
            similarity_matrix = cosine_similarity(tfidf_matrix)
            return similarity_matrix
        except:
            # Return identity matrix if TF-IDF fails
            n = len(texts)
            return np.eye(n)
    
    def combine_file_contents(self, files_dict: Dict[str, str], max_length: int = 50000) -> str:
        """Combine all file contents into a single string (limited length)"""
        combined = []
        total_length = 0
        for file_path, content in sorted(files_dict.items()):
            if content.strip():
                if total_length + len(content) > max_length:
                    # Truncate to avoid memory issues
                    remaining = max_length - total_length
                    if remaining > 0:
                        combined.append(content[:remaining])
                    break
                combined.append(content)
                total_length += len(content)
        return '\n'.join(combined)
    
    def compute_similarity(self, project1_data: Dict, project2_data: Dict) -> float:
        """Compute textual similarity between two projects"""
        # Combine all files from each project
        text1 = self.combine_file_contents(project1_data.get('files', {}))
        text2 = self.combine_file_contents(project2_data.get('files', {}))
        
        if not text1 or not text2:
            return 0.0
        
        # Only use TF-IDF similarity for performance (difflib is too slow)
        tfidf_sim_matrix = self.tfidf_similarity([text1, text2])
        tfidf_sim = tfidf_sim_matrix[0, 1]
        
        return tfidf_sim
    
    def compute_file_level_similarity(self, 
                                     project1_data: Dict, 
                                     project2_data: Dict) -> Dict:
        """Compute similarity at individual file level"""
        files1 = project1_data.get('files', {})
        files2 = project2_data.get('files', {})
        
        # Find common file names (relative paths)
        common_files = set(files1.keys()) & set(files2.keys())
        
        if not common_files:
            return {'common_files': 0, 'avg_similarity': 0.0}
        
        similarities = []
        for file_name in common_files:
            sim = self.sequence_matcher_similarity(
                files1[file_name],
                files2[file_name]
            )
            similarities.append(sim)
        
        return {
            'common_files': len(common_files),
            'avg_similarity': np.mean(similarities) if similarities else 0.0,
            'max_similarity': np.max(similarities) if similarities else 0.0
        }
    
    def compute_pairwise_similarity(self, 
                                   project_folders: List[Path],
                                   preprocessed_data: Dict) -> List[Dict]:
        """Compute pairwise similarity for all projects"""
        results = []
        n = len(project_folders)
        
        for i in range(n):
            for j in range(i, n):
                proj1_name = project_folders[i].name
                proj2_name = project_folders[j].name
                
                if proj1_name not in preprocessed_data or proj2_name not in preprocessed_data:
                    continue
                
                proj1_data = preprocessed_data[proj1_name]
                proj2_data = preprocessed_data[proj2_name]
                
                # Compute overall similarity
                similarity = self.compute_similarity(proj1_data, proj2_data)
                
                # Simplified file details without detailed comparison
                files1 = proj1_data.get('files', {})
                files2 = proj2_data.get('files', {})
                common_files = len(set(files1.keys()) & set(files2.keys()))
                
                results.append({
                    'project1': proj1_name,
                    'project2': proj2_name,
                    'textual_similarity': similarity,
                    'common_files': common_files,
                    'file_avg_similarity': similarity  # Use overall as approximation
                })
                
                if i % 5 == 0 and j == i:
                    print(f"  Processed {i+1}/{n} projects...")
        
        return results
    
    def create_similarity_matrix(self, results: List[Dict]) -> pd.DataFrame:
        """Create NxN similarity matrix from pairwise results"""
        # Get unique project names
        projects = sorted(set(
            [r['project1'] for r in results] + 
            [r['project2'] for r in results]
        ))
        
        n = len(projects)
        matrix = np.zeros((n, n))
        
        # Fill matrix
        for result in results:
            i = projects.index(result['project1'])
            j = projects.index(result['project2'])
            
            sim = result['textual_similarity']
            matrix[i, j] = sim
            matrix[j, i] = sim  # Symmetric matrix
        
        # Create DataFrame
        df = pd.DataFrame(matrix, index=projects, columns=projects)
        return df


if __name__ == '__main__':
    # Test textual similarity
    analyzer = TextualSimilarity()
    
    text1 = "function hello() { return 'world'; }"
    text2 = "function hello() { return 'earth'; }"
    
    sim = analyzer.sequence_matcher_similarity(text1, text2)
    print(f"Similarity: {sim:.3f}")
