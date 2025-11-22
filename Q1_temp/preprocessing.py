"""
Code Preprocessing Module
Handles removal of comments, normalization, and file identification
"""

import os
import re
from pathlib import Path
from typing import Dict, List, Set


class CodePreprocessor:
    """Preprocesses code files for similarity analysis"""
    
    # File extensions to process
    COMPARABLE_EXTENSIONS = {'.js', '.jsx', '.json', '.css', '.ts', '.tsx'}
    
    def __init__(self):
        self.stats = {}
    
    def remove_js_comments(self, code: str) -> str:
        """Remove single-line and multi-line comments from JavaScript/JSX code"""
        # Remove multi-line comments /* ... */
        code = re.sub(r'/\*[\s\S]*?\*/', '', code)
        
        # Remove single-line comments // ...
        code = re.sub(r'//.*', '', code)
        
        return code
    
    def remove_css_comments(self, code: str) -> str:
        """Remove comments from CSS files"""
        # Remove multi-line comments /* ... */
        code = re.sub(r'/\*[\s\S]*?\*/', '', code)
        return code
    
    def normalize_whitespace(self, code: str) -> str:
        """Normalize indentation and spacing"""
        # Replace tabs with spaces
        code = code.replace('\t', '    ')
        
        # Remove trailing whitespace
        lines = code.split('\n')
        lines = [line.rstrip() for line in lines]
        
        # Remove multiple blank lines
        normalized_lines = []
        prev_blank = False
        for line in lines:
            if line.strip() == '':
                if not prev_blank:
                    normalized_lines.append('')
                prev_blank = True
            else:
                normalized_lines.append(line)
                prev_blank = False
        
        return '\n'.join(normalized_lines)
    
    def preprocess_file(self, file_path: Path) -> str:
        """Preprocess a single file"""
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            # Remove comments based on file type
            ext = file_path.suffix.lower()
            if ext in {'.js', '.jsx', '.ts', '.tsx'}:
                content = self.remove_js_comments(content)
            elif ext == '.css':
                content = self.remove_css_comments(content)
            # JSON files don't have comments in standard format
            
            # Normalize whitespace
            content = self.normalize_whitespace(content)
            
            return content
        except Exception as e:
            print(f"Error processing {file_path}: {e}")
            return ""
    
    def get_comparable_files(self, project_dir: Path) -> List[Path]:
        """Get all comparable files from a project directory"""
        comparable_files = []
        
        # Directories to exclude
        exclude_dirs = {
            'node_modules', '.git', 'build', 'dist', 
            '__pycache__', '.vscode', '.idea', 'coverage',
            'public', 'assets', 'images', 'fonts'
        }
        
        for root, dirs, files in os.walk(project_dir):
            # Remove excluded directories
            dirs[:] = [d for d in dirs if d not in exclude_dirs]
            
            for file in files:
                file_path = Path(root) / file
                if file_path.suffix.lower() in self.COMPARABLE_EXTENSIONS:
                    comparable_files.append(file_path)
        
        return comparable_files
    
    def preprocess_project(self, project_dir: Path) -> Dict:
        """Preprocess an entire project"""
        comparable_files = self.get_comparable_files(project_dir)
        
        preprocessed_files = {}
        total_loc = 0
        
        for file_path in comparable_files:
            preprocessed_content = self.preprocess_file(file_path)
            
            # Calculate relative path for storage
            rel_path = file_path.relative_to(project_dir)
            
            preprocessed_files[str(rel_path)] = preprocessed_content
            
            # Count lines of code
            loc = len([line for line in preprocessed_content.split('\n') 
                      if line.strip()])
            total_loc += loc
        
        return {
            'files': preprocessed_files,
            'total_files': len(preprocessed_files),
            'total_loc': total_loc,
            'file_types': self._count_file_types(comparable_files)
        }
    
    def _count_file_types(self, files: List[Path]) -> Dict[str, int]:
        """Count files by extension"""
        counts = {}
        for file in files:
            ext = file.suffix.lower()
            counts[ext] = counts.get(ext, 0) + 1
        return counts


if __name__ == '__main__':
    # Test preprocessing
    preprocessor = CodePreprocessor()
    test_code = """
    // This is a comment
    function test() {
        /* Multi-line
           comment */
        return 42;
    }
    """
    
    cleaned = preprocessor.remove_js_comments(test_code)
    print("Original:")
    print(test_code)
    print("\nCleaned:")
    print(cleaned)
