import pandas as pd
import numpy as np
import matplotlib as plt
import seaborn as sbn

data_path = "/Users/dmitrii/PycharmProjects/Netflix_recommendation_AI/data/2/movie_titles.csv"


def parse_netflix(file_path):
    ratings = []
    current_movie = None
    with open(file_path, 'r', encoding='latin-1') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            if line.endswith(':'):
                current_movie = int(line[:-1])
                continue
            parts = line.split(',')
            if len(parts) != 3:
                print(f"⚠️ Строка {line_num} пропущена: {line[:50]}...")
                continue
            try:
                user_id, rating, date = parts
                ratings.append({
                    'movie_id': current_movie,
                    'user_id': int(user_id),
                    'rating': float(rating),
                    'date': date
                })
            except ValueError as e:
                print(f"❌ Ошибка в строке {line_num}: {e}")
                continue
    return pd.DataFrame(ratings)



# Использование
df = parse_netflix(data_path)
print(df.columns)