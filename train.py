# train.py

from environment import RecipeEnvironment
from agent import QLearningAgent
import json
import pprint

# --- 1. KHỞI TẠO ---
env = RecipeEnvironment()
agent = QLearningAgent(
    alpha=0.1, 
    gamma=0.9, 
    epsilon=1.0, 
    min_epsilon=0.01,
    decay_rate=0.005
)
num_episodes = 50000

print("--- 2. BẮT ĐẦU HUẤN LUYỆN ---")
for episode in range(num_episodes):
    state = env.reset()
    possible_actions = env.get_possible_actions()
    action = agent.choose_action(state, possible_actions)
    next_state, reward, done = env.step(action)
    agent.learn(state, action, reward, next_state)
    agent.update_epsilon(episode)

    if (episode + 1) % 5000 == 0:
        print(f"Hoàn thành Episode {episode + 1}/{num_episodes}...")

print("\n--- 3. HUẤN LUYỆN HOÀN TẤT ---")

# --- 4. CHUẨN HÓA VÀ ĐỊNH DẠNG KẾT QUẢ ---
all_q_values = [q for state_values in agent.q_table.values() for q in state_values.values()]
min_q = min(all_q_values) if all_q_values else 0
max_q = max(all_q_values) if all_q_values else 0
q_range = max_q - min_q
if q_range == 0:
    q_range = 1


# ==============================================================================

normalized_q_table = {}
for state, actions in agent.q_table.items():
    state_key = str(state)
    normalized_q_table[state_key] = {}
    for action, q_value in actions.items():
        normalized_value = 100 * (q_value - min_q) / q_range
        normalized_q_table[state_key][action] = round(normalized_value, 3)

# --- 5. LƯU VÀ IN KẾT QUẢ ---
with open('q_table_normalized.json', 'w', encoding='utf-8') as f:
    json.dump(normalized_q_table, f,     ensure_ascii=False, indent=4)

print("\nĐã lưu Q-table (thang điểm 0-100) vào file 'q_table_normalized.json'")
print("\nBảng điểm chất lượng món ăn (0-100):")
pprint.pprint(normalized_q_table)