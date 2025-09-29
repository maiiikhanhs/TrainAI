# agent.py

import random
import math
from collections import defaultdict

class QLearningAgent:
    """
    Chứa logic của AI, bao gồm Q-table và thuật toán học.
    """
    def __init__(self, alpha, gamma, epsilon, min_epsilon, decay_rate):
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        self.min_epsilon = min_epsilon
        self.decay_rate = decay_rate
        self.q_table = defaultdict(lambda: defaultdict(float))

    def choose_action(self, state, possible_actions):
        """Chọn hành động bằng chính sách ε-greedy."""
        if random.uniform(0, 1) < self.epsilon:
            return random.choice(possible_actions)
        else:
            q_values_for_state = self.q_table.get(state, {})
            if not q_values_for_state:
                return random.choice(possible_actions)
            return max(q_values_for_state, key=q_values_for_state.get)

    def learn(self, state, action, reward, next_state):
        """Cập nhật Q-table bằng phương trình Bellman."""
        old_q_value = self.q_table[state][action]
        next_max_q = 0
        if self.q_table[next_state]:
            next_max_q = max(self.q_table[next_state].values())
        new_q_value = old_q_value + self.alpha * (reward + self.gamma * next_max_q - old_q_value)
        self.q_table[state][action] = new_q_value

    def update_epsilon(self, episode):
        """Giảm dần epsilon sau mỗi phiên học."""
        self.epsilon = self.min_epsilon + \
            (1.0 - self.min_epsilon) * math.exp(-self.decay_rate * episode)