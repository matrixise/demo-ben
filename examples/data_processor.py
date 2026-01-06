"""
Processeur de données
Démontre le traitement et l'analyse de données
"""

import json
import csv
from typing import List, Dict
from collections import Counter
from statistics import mean, median


class DataProcessor:
    """Classe pour traiter et analyser des données"""

    def __init__(self, data: List[Dict]):
        self.data = data

    def filter_by(self, key: str, value: any) -> List[Dict]:
        """Filtre les données par clé/valeur"""
        return [item for item in self.data if item.get(key) == value]

    def group_by(self, key: str) -> Dict[any, List[Dict]]:
        """Groupe les données par une clé"""
        groups = {}
        for item in self.data:
            group_key = item.get(key)
            if group_key not in groups:
                groups[group_key] = []
            groups[group_key].append(item)
        return groups

    def aggregate(self, key: str, operation: str = 'sum') -> float:
        """Agrège des valeurs numériques"""
        values = [item.get(key, 0) for item in self.data if isinstance(item.get(key), (int, float))]

        if not values:
            return 0

        operations = {
            'sum': sum,
            'mean': mean,
            'median': median,
            'min': min,
            'max': max,
        }

        return operations.get(operation, sum)(values)

    def count_values(self, key: str) -> Dict[any, int]:
        """Compte les occurrences de valeurs"""
        values = [item.get(key) for item in self.data if key in item]
        return dict(Counter(values))

    def to_csv(self, filename: str):
        """Exporte les données en CSV"""
        if not self.data:
            return

        keys = self.data[0].keys()
        with open(filename, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(self.data)

    def to_json(self, filename: str):
        """Exporte les données en JSON"""
        with open(filename, 'w') as f:
            json.dump(self.data, f, indent=2)


def main():
    """Exemple d'utilisation"""

    # Données d'exemple
    sales_data = [
        {'product': 'Laptop', 'category': 'Electronics', 'price': 1200, 'quantity': 5},
        {'product': 'Mouse', 'category': 'Electronics', 'price': 25, 'quantity': 50},
        {'product': 'Desk', 'category': 'Furniture', 'price': 300, 'quantity': 10},
        {'product': 'Chair', 'category': 'Furniture', 'price': 150, 'quantity': 20},
        {'product': 'Monitor', 'category': 'Electronics', 'price': 400, 'quantity': 8},
    ]

    processor = DataProcessor(sales_data)

    print("Analyse des données de vente:\n")

    # Filtrage
    electronics = processor.filter_by('category', 'Electronics')
    print(f"Produits électroniques: {len(electronics)}")

    # Groupement
    by_category = processor.group_by('category')
    print(f"Catégories: {list(by_category.keys())}")

    # Agrégation
    total_revenue = sum(item['price'] * item['quantity'] for item in sales_data)
    avg_price = processor.aggregate('price', 'mean')
    print(f"Revenu total: ${total_revenue}")
    print(f"Prix moyen: ${avg_price:.2f}")

    # Comptage
    category_counts = processor.count_values('category')
    print(f"Produits par catégorie: {category_counts}")


if __name__ == '__main__':
    main()
