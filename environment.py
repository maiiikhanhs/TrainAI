# environment.py

import random

class RecipeEnvironment:
    """
    Mô phỏng môi trường tương tác của AI (tủ lạnh và công thức).
    """
    def __init__(self):
        self.all_ingredients = {'thịt', 'trứng', 'cà chua', 'hành'}
        self.recipes = {
            'trứng chiên cà chua': {'trứng', 'cà chua', 'hành'},
            'thịt xào cà chua': {'thịt', 'cà chua', 'hành'},
            'trứng xào thịt': {'trứng', 'thịt'}
        }
        self.reset()

    def reset(self):
        """Khởi tạo lại môi trường với nguyên liệu ngẫu nhiên."""
        self.available_ingredients = set(random.sample(
            list(self.all_ingredients), k=random.randint(2, 3)
        ))
        return self._get_state()

    def _get_state(self):
        """Trả về trạng thái hiện tại dưới dạng tuple có thể băm (hashable)."""
        return tuple(sorted(list(self.available_ingredients)))

    def get_possible_actions(self):
        """Lấy danh sách các hành động (món ăn) có thể gợi ý."""
        return list(self.recipes.keys())

    def step(self, action):
        """Thực hiện hành động và trả về kết quả từ môi trường."""
        recipe_ingredients = self.recipes[action]
        num_missing = len(recipe_ingredients - self.available_ingredients)
        
        # Hàm thưởng
        reward = 0
        if num_missing == 0:
            reward = 10  # Thưởng cao nhất
        elif num_missing == 1:
            reward = 1   # Thưởng khuyến khích
        else:
            reward = -5  # Phạt
            
        done = True
        next_state = self.reset()
        return next_state, reward, done