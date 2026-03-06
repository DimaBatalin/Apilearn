
import json
import os

class CinemaManagerJSON:
    def __init__(self, data_file='data/cinema.json'):
        self.data_file = data_file
        self.places = self._load_places()
    
    def _load_places(self):
        """Загрузка данных из JSON файла"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return self._create_default_places()
        return self._create_default_places()
    
    def _create_default_places(self):
        """Создание структуры по умолчанию"""
        return [[[0] for _ in range(5)] for _ in range(5)]
    
    def _save_places(self):
        """Сохранение данных в JSON файл"""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.places, f, indent=2)
    
    def get_places(self):
        return self.places
    
    def book_place(self, row, col):
        if 0 <= row < 5 and 0 <= col < 5 and self.places[row][col][0] == 0:
            self.places[row][col][0] = 1
            self._save_places()
            return True
        return False
    