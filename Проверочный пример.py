"""Контрольный пример с вызовом функций проекта."""
import json
from cycle_project.algorithms import hashing
links = {0: 1, 1: 2, 2: 3, 3: 4, 4: 2}
found = hashing(0, links.get)
result = {'метод': 'Хеширование', 'начало': found.mu, 'длина': found.lam}
print(json.dumps(result, ensure_ascii=False, indent=2))
