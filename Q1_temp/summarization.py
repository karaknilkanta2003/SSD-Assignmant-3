"""
Project Summarization Module
Generates statistics about project structure and components
"""

import os
import re
import json
from pathlib import Path
from typing import Dict, List


class ProjectSummarizer:
    """Summarizes project statistics"""
    
    def __init__(self):
        self.stats = {}
    
    def count_files_and_folders(self, project_dir: Path) -> Dict:
        """Count total files and folders"""
        exclude_dirs = {
            'node_modules', '.git', 'build', 'dist',
            '__pycache__', '.vscode', '.idea', 'coverage'
        }
        
        total_files = 0
        total_folders = 0
        
        for root, dirs, files in os.walk(project_dir):
            # Filter excluded directories
            dirs[:] = [d for d in dirs if d not in exclude_dirs]
            
            total_folders += len(dirs)
            total_files += len(files)
        
        return {
            'total_files': total_files,
            'total_folders': total_folders
        }
    
    def count_lines_of_code(self, project_dir: Path) -> int:
        """Count total lines of code"""
        extensions = {'.js', '.jsx', '.ts', '.tsx', '.css', '.json'}
        exclude_dirs = {
            'node_modules', '.git', 'build', 'dist',
            '__pycache__', '.vscode', '.idea', 'coverage'
        }
        
        total_loc = 0
        
        for root, dirs, files in os.walk(project_dir):
            dirs[:] = [d for d in dirs if d not in exclude_dirs]
            
            for file in files:
                if Path(file).suffix.lower() in extensions:
                    file_path = Path(root) / file
                    try:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            lines = f.readlines()
                            # Count non-empty lines
                            loc = len([line for line in lines if line.strip()])
                            total_loc += loc
                    except:
                        pass
        
        return total_loc
    
    def count_react_components(self, project_dir: Path) -> int:
        """Count React components (files with React imports or JSX)"""
        component_files = set()
        exclude_dirs = {
            'node_modules', '.git', 'build', 'dist',
            '__pycache__', '.vscode', '.idea', 'coverage'
        }
        
        for root, dirs, files in os.walk(project_dir):
            dirs[:] = [d for d in dirs if d not in exclude_dirs]
            
            for file in files:
                if file.endswith(('.jsx', '.tsx', '.js', '.ts')):
                    file_path = Path(root) / file
                    try:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                            # Check for React imports or JSX syntax
                            if ('import React' in content or 
                                'from "react"' in content or
                                'from \'react\'' in content or
                                re.search(r'<\w+[^>]*>', content)):
                                component_files.add(file_path)
                    except:
                        pass
        
        return len(component_files)
    
    def count_express_routes(self, project_dir: Path) -> int:
        """Count Express route definitions"""
        route_count = 0
        exclude_dirs = {
            'node_modules', '.git', 'build', 'dist',
            '__pycache__', '.vscode', '.idea', 'coverage'
        }
        
        for root, dirs, files in os.walk(project_dir):
            dirs[:] = [d for d in dirs if d not in exclude_dirs]
            
            for file in files:
                if file.endswith(('.js', '.ts')):
                    file_path = Path(root) / file
                    try:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                            # Count route definitions
                            route_count += len(re.findall(
                                r'(router|app)\.(get|post|put|delete|patch)',
                                content,
                                re.IGNORECASE
                            ))
                    except:
                        pass
        
        return route_count
    
    def count_mongoose_models(self, project_dir: Path) -> int:
        """Count Mongoose model definitions"""
        model_count = 0
        exclude_dirs = {
            'node_modules', '.git', 'build', 'dist',
            '__pycache__', '.vscode', '.idea', 'coverage'
        }
        
        for root, dirs, files in os.walk(project_dir):
            dirs[:] = [d for d in dirs if d not in exclude_dirs]
            
            for file in files:
                if file.endswith(('.js', '.ts')):
                    file_path = Path(root) / file
                    try:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                            # Count Schema definitions
                            model_count += len(re.findall(
                                r'new\s+\w*Schema\s*\(',
                                content
                            ))
                    except:
                        pass
        
        return model_count
    
    def get_package_json_info(self, project_dir: Path) -> Dict:
        """Extract information from package.json"""
        package_json_path = project_dir / 'package.json'
        
        if not package_json_path.exists():
            return {}
        
        try:
            with open(package_json_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                
                return {
                    'name': data.get('name', ''),
                    'version': data.get('version', ''),
                    'dependencies_count': len(data.get('dependencies', {})),
                    'dev_dependencies_count': len(data.get('devDependencies', {}))
                }
        except:
            return {}
    
    def summarize_project(self, project_dir: Path) -> Dict:
        """Generate comprehensive project summary"""
        summary = {}
        
        # Basic counts
        file_folder_counts = self.count_files_and_folders(project_dir)
        summary.update(file_folder_counts)
        
        # Lines of code
        summary['total_loc'] = self.count_lines_of_code(project_dir)
        
        # MERN stack components
        summary['react_components'] = self.count_react_components(project_dir)
        summary['express_routes'] = self.count_express_routes(project_dir)
        summary['mongoose_models'] = self.count_mongoose_models(project_dir)
        
        # Package info
        package_info = self.get_package_json_info(project_dir)
        summary.update(package_info)
        
        return summary


if __name__ == '__main__':
    # Test summarization
    summarizer = ProjectSummarizer()
    test_dir = Path('.')
    summary = summarizer.summarize_project(test_dir)
    print(json.dumps(summary, indent=2))
