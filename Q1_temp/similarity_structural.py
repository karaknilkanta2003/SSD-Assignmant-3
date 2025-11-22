"""
Structural Similarity Analysis Module
Implements AST comparison, route matching, and schema analysis
"""

import json
import re
import pandas as pd
import numpy as np
from pathlib import Path
from typing import Dict, List, Set, Tuple


class StructuralSimilarity:
    """Computes structural similarity using AST and pattern matching"""
    
    def __init__(self):
        self.route_patterns = []
        self.schema_patterns = []
    
    def extract_function_signatures(self, code: str) -> Set[str]:
        """Extract function names and signatures"""
        signatures = set()
        
        # Match function declarations
        func_pattern = r'function\s+(\w+)\s*\([^)]*\)'
        signatures.update(re.findall(func_pattern, code))
        
        # Match arrow functions assigned to variables
        arrow_pattern = r'(?:const|let|var)\s+(\w+)\s*=\s*\([^)]*\)\s*=>'
        signatures.update(re.findall(arrow_pattern, code))
        
        # Match class methods
        method_pattern = r'(\w+)\s*\([^)]*\)\s*\{'
        signatures.update(re.findall(method_pattern, code))
        
        return signatures
    
    def extract_import_statements(self, code: str) -> Set[str]:
        """Extract import statements"""
        imports = set()
        
        # ES6 imports
        import_pattern = r'import\s+.*?from\s+[\'"]([^\'"]+)[\'"]'
        imports.update(re.findall(import_pattern, code))
        
        # Require statements
        require_pattern = r'require\s*\(\s*[\'"]([^\'"]+)[\'"]\s*\)'
        imports.update(re.findall(require_pattern, code))
        
        return imports
    
    def extract_express_routes(self, code: str) -> List[Dict]:
        """Extract Express route definitions"""
        routes = []
        
        # Pattern: router.get('/path', ...)
        route_pattern = r'(?:router|app)\.(get|post|put|delete|patch)\s*\(\s*[\'"]([^\'"]+)[\'"]'
        matches = re.findall(route_pattern, code, re.IGNORECASE)
        
        for method, path in matches:
            routes.append({
                'method': method.lower(),
                'path': path
            })
        
        return routes
    
    def extract_mongoose_schemas(self, code: str) -> List[Dict]:
        """Extract Mongoose schema definitions"""
        schemas = []
        
        # Find Schema definitions
        schema_pattern = r'new\s+\w*Schema\s*\(\s*\{([^}]+)\}'
        matches = re.findall(schema_pattern, code, re.DOTALL)
        
        for match in matches:
            # Extract field names
            field_pattern = r'(\w+)\s*:'
            fields = re.findall(field_pattern, match)
            schemas.append({
                'fields': set(fields)
            })
        
        return schemas
    
    def extract_react_components(self, code: str) -> Set[str]:
        """Extract React component names"""
        components = set()
        
        # Function components
        func_comp_pattern = r'(?:function|const)\s+([A-Z]\w+)\s*\('
        components.update(re.findall(func_comp_pattern, code))
        
        # Class components
        class_comp_pattern = r'class\s+([A-Z]\w+)\s+extends\s+(?:React\.)?Component'
        components.update(re.findall(class_comp_pattern, code))
        
        return components
    
    def extract_jsx_elements(self, code: str) -> Set[str]:
        """Extract JSX element types"""
        elements = set()
        
        # Match JSX opening tags
        jsx_pattern = r'<([A-Z][a-zA-Z0-9]*)'
        elements.update(re.findall(jsx_pattern, code))
        
        return elements
    
    def parse_json_schema(self, json_str: str) -> Set[str]:
        """Extract keys from JSON structure"""
        try:
            data = json.loads(json_str)
            return self._extract_keys(data)
        except:
            return set()
    
    def _extract_keys(self, obj, prefix='') -> Set[str]:
        """Recursively extract all keys from nested JSON"""
        keys = set()
        
        if isinstance(obj, dict):
            for key, value in obj.items():
                full_key = f"{prefix}.{key}" if prefix else key
                keys.add(full_key)
                keys.update(self._extract_keys(value, full_key))
        elif isinstance(obj, list) and obj:
            keys.update(self._extract_keys(obj[0], prefix))
        
        return keys
    
    def compute_set_similarity(self, set1: Set, set2: Set) -> float:
        """Compute Jaccard similarity between two sets"""
        if not set1 and not set2:
            return 1.0
        if not set1 or not set2:
            return 0.0
        
        intersection = len(set1 & set2)
        union = len(set1 | set2)
        
        return intersection / union if union > 0 else 0.0
    
    def analyze_project_structure(self, project_data: Dict) -> Dict:
        """Analyze structural elements of a project"""
        files = project_data.get('files', {})
        
        all_functions = set()
        all_imports = set()
        all_routes = []
        all_schemas = []
        all_components = set()
        all_jsx_elements = set()
        all_json_keys = set()
        
        # Limit number of files to analyze for performance
        file_items = list(files.items())[:100]  # Only analyze first 100 files
        
        for file_path, content in file_items:
            ext = Path(file_path).suffix.lower()
            
            if ext in {'.js', '.jsx', '.ts', '.tsx'}:
                all_functions.update(self.extract_function_signatures(content))
                all_imports.update(self.extract_import_statements(content))
                all_routes.extend(self.extract_express_routes(content))
                all_schemas.extend(self.extract_mongoose_schemas(content))
                all_components.update(self.extract_react_components(content))
                all_jsx_elements.update(self.extract_jsx_elements(content))
            
            elif ext == '.json':
                all_json_keys.update(self.parse_json_schema(content))
        
        return {
            'functions': all_functions,
            'imports': all_imports,
            'routes': all_routes,
            'schemas': all_schemas,
            'components': all_components,
            'jsx_elements': all_jsx_elements,
            'json_keys': all_json_keys
        }
    
    def compute_route_similarity(self, routes1: List[Dict], routes2: List[Dict]) -> float:
        """Compute similarity between route definitions"""
        if not routes1 and not routes2:
            return 1.0
        if not routes1 or not routes2:
            return 0.0
        
        # Extract route paths
        paths1 = {r['path'] for r in routes1}
        paths2 = {r['path'] for r in routes2}
        
        return self.compute_set_similarity(paths1, paths2)
    
    def compute_schema_similarity(self, schemas1: List[Dict], schemas2: List[Dict]) -> float:
        """Compute similarity between schema definitions"""
        if not schemas1 and not schemas2:
            return 1.0
        if not schemas1 or not schemas2:
            return 0.0
        
        # Combine all fields from all schemas
        fields1 = set()
        for schema in schemas1:
            fields1.update(schema.get('fields', set()))
        
        fields2 = set()
        for schema in schemas2:
            fields2.update(schema.get('fields', set()))
        
        return self.compute_set_similarity(fields1, fields2)
    
    def compute_similarity(self, project1_data: Dict, project2_data: Dict) -> float:
        """Compute overall structural similarity"""
        struct1 = self.analyze_project_structure(project1_data)
        struct2 = self.analyze_project_structure(project2_data)
        
        # Compute individual similarities
        func_sim = self.compute_set_similarity(struct1['functions'], struct2['functions'])
        import_sim = self.compute_set_similarity(struct1['imports'], struct2['imports'])
        route_sim = self.compute_route_similarity(struct1['routes'], struct2['routes'])
        schema_sim = self.compute_schema_similarity(struct1['schemas'], struct2['schemas'])
        comp_sim = self.compute_set_similarity(struct1['components'], struct2['components'])
        jsx_sim = self.compute_set_similarity(struct1['jsx_elements'], struct2['jsx_elements'])
        json_sim = self.compute_set_similarity(struct1['json_keys'], struct2['json_keys'])
        
        # Weighted average
        weights = {
            'functions': 0.2,
            'imports': 0.1,
            'routes': 0.2,
            'schemas': 0.2,
            'components': 0.15,
            'jsx': 0.1,
            'json': 0.05
        }
        
        similarity = (
            weights['functions'] * func_sim +
            weights['imports'] * import_sim +
            weights['routes'] * route_sim +
            weights['schemas'] * schema_sim +
            weights['components'] * comp_sim +
            weights['jsx'] * jsx_sim +
            weights['json'] * json_sim
        )
        
        return similarity
    
    def compute_pairwise_similarity(self,
                                   project_folders: List[Path],
                                   preprocessed_data: Dict) -> List[Dict]:
        """Compute pairwise structural similarity"""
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
                
                similarity = self.compute_similarity(proj1_data, proj2_data)
                
                results.append({
                    'project1': proj1_name,
                    'project2': proj2_name,
                    'structural_similarity': similarity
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
            
            sim = result['structural_similarity']
            matrix[i, j] = sim
            matrix[j, i] = sim
        
        df = pd.DataFrame(matrix, index=projects, columns=projects)
        return df


if __name__ == '__main__':
    # Test structural analysis
    analyzer = StructuralSimilarity()
    
    code = """
    import React from 'react';
    
    function MyComponent() {
        return <div>Hello</div>;
    }
    
    router.get('/api/users', (req, res) => {});
    """
    
    funcs = analyzer.extract_function_signatures(code)
    imports = analyzer.extract_import_statements(code)
    routes = analyzer.extract_express_routes(code)
    
    print(f"Functions: {funcs}")
    print(f"Imports: {imports}")
    print(f"Routes: {routes}")
