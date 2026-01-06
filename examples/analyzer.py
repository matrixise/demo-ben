"""
Analyseur de code Python
Démontre comment analyser et extraire des informations d'un fichier Python
"""

import ast
from typing import List, Dict


class CodeAnalyzer:
    """Analyseur de code Python utilisant l'AST"""

    def __init__(self, code: str):
        self.code = code
        self.tree = ast.parse(code)

    def get_functions(self) -> List[Dict[str, any]]:
        """Extrait toutes les fonctions du code"""
        functions = []
        for node in ast.walk(self.tree):
            if isinstance(node, ast.FunctionDef):
                functions.append({
                    'name': node.name,
                    'line': node.lineno,
                    'args': [arg.arg for arg in node.args.args],
                    'docstring': ast.get_docstring(node)
                })
        return functions

    def get_classes(self) -> List[Dict[str, any]]:
        """Extrait toutes les classes du code"""
        classes = []
        for node in ast.walk(self.tree):
            if isinstance(node, ast.ClassDef):
                methods = [n.name for n in node.body if isinstance(n, ast.FunctionDef)]
                classes.append({
                    'name': node.name,
                    'line': node.lineno,
                    'methods': methods,
                    'docstring': ast.get_docstring(node)
                })
        return classes

    def get_imports(self) -> List[str]:
        """Extrait tous les imports"""
        imports = []
        for node in ast.walk(self.tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                module = node.module or ''
                for alias in node.names:
                    imports.append(f"{module}.{alias.name}" if module else alias.name)
        return imports

    def analyze(self) -> Dict:
        """Analyse complète du code"""
        return {
            'functions': self.get_functions(),
            'classes': self.get_classes(),
            'imports': self.get_imports(),
            'lines': len(self.code.split('\n'))
        }


def main():
    """Exemple d'utilisation"""
    sample_code = """
import os
from pathlib import Path

class Example:
    def __init__(self):
        self.value = 42

    def method(self, x):
        return x * 2

def hello(name):
    print(f"Hello, {name}!")
"""

    analyzer = CodeAnalyzer(sample_code)
    results = analyzer.analyze()

    print("Analyse du code:")
    print(f"Lignes: {results['lines']}")
    print(f"Fonctions: {len(results['functions'])}")
    print(f"Classes: {len(results['classes'])}")
    print(f"Imports: {', '.join(results['imports'])}")


if __name__ == '__main__':
    main()
