"""
Tests pour le processeur de données
"""

import pytest
from examples.data_processor import DataProcessor


@pytest.fixture
def sample_data():
    """Données de test"""
    return [
        {'name': 'Alice', 'age': 30, 'city': 'Paris'},
        {'name': 'Bob', 'age': 25, 'city': 'Lyon'},
        {'name': 'Charlie', 'age': 30, 'city': 'Paris'},
        {'name': 'Diana', 'age': 35, 'city': 'Lyon'},
    ]


def test_filter_by(sample_data):
    """Test du filtrage"""
    processor = DataProcessor(sample_data)
    result = processor.filter_by('city', 'Paris')

    assert len(result) == 2
    assert all(item['city'] == 'Paris' for item in result)


def test_group_by(sample_data):
    """Test du groupement"""
    processor = DataProcessor(sample_data)
    result = processor.group_by('city')

    assert 'Paris' in result
    assert 'Lyon' in result
    assert len(result['Paris']) == 2
    assert len(result['Lyon']) == 2


def test_aggregate(sample_data):
    """Test de l'agrégation"""
    processor = DataProcessor(sample_data)

    total = processor.aggregate('age', 'sum')
    assert total == 120

    avg = processor.aggregate('age', 'mean')
    assert avg == 30

    min_age = processor.aggregate('age', 'min')
    assert min_age == 25

    max_age = processor.aggregate('age', 'max')
    assert max_age == 35


def test_count_values(sample_data):
    """Test du comptage"""
    processor = DataProcessor(sample_data)
    result = processor.count_values('city')

    assert result['Paris'] == 2
    assert result['Lyon'] == 2


def test_count_values_with_age(sample_data):
    """Test du comptage des âges"""
    processor = DataProcessor(sample_data)
    result = processor.count_values('age')

    assert result[30] == 2
    assert result[25] == 1
    assert result[35] == 1
