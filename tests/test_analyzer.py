"""
Tests pour l'analyseur de code
"""

import pytest
from examples.analyzer import CodeAnalyzer


def test_get_functions():
    """Test de l'extraction des fonctions"""
    code = """
def hello():
    pass

def world(x, y):
    return x + y
"""
    analyzer = CodeAnalyzer(code)
    functions = analyzer.get_functions()

    assert len(functions) == 2
    assert functions[0]['name'] == 'hello'
    assert functions[1]['name'] == 'world'
    assert functions[1]['args'] == ['x', 'y']


def test_get_classes():
    """Test de l'extraction des classes"""
    code = """
class MyClass:
    def method1(self):
        pass

    def method2(self):
        pass
"""
    analyzer = CodeAnalyzer(code)
    classes = analyzer.get_classes()

    assert len(classes) == 1
    assert classes[0]['name'] == 'MyClass'
    assert 'method1' in classes[0]['methods']
    assert 'method2' in classes[0]['methods']


def test_get_imports():
    """Test de l'extraction des imports"""
    code = """
import os
import sys
from pathlib import Path
from typing import List, Dict
"""
    analyzer = CodeAnalyzer(code)
    imports = analyzer.get_imports()

    assert 'os' in imports
    assert 'sys' in imports
    assert 'pathlib.Path' in imports


def test_analyze():
    """Test de l'analyse complète"""
    code = """
import os

class Example:
    def method(self):
        pass

def func():
    pass
"""
    analyzer = CodeAnalyzer(code)
    results = analyzer.analyze()

    assert 'functions' in results
    assert 'classes' in results
    assert 'imports' in results
    assert 'lines' in results
    assert results['lines'] > 0
