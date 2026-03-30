from kitchen_env import KitchenStoreEnv
import random

random.seed(42)

env = KitchenStoreEnv()
state = env.reset()

for step in range(100):
    action = random.choice([
        {"type": "sell", "item": "pan", "quantity": 1},
        {"type": "sell", "item": "knife", "quantity": 2},
        {"type": "restock", "item": "plate", "quantity": 3},
        {"type": "change_price", "item": "pan", "price": random.randint(400, 700)}
    ])

    state, reward, done, _ = env.step(action)

    if done:
        break

print("Final Cash:", state.cash)