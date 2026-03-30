from pydantic import BaseModel
from typing import Dict

# =======================
# MODELS
# =======================

class Item(BaseModel):
    name: str
    price: float
    stock: int

class State(BaseModel):
    inventory: Dict[str, Item]
    cash: float
    last_action: str
    done: bool


# =======================
# ENVIRONMENT
# =======================

class KitchenStoreEnv:
    def __init__(self):
        self.reset()

    def reset(self):
        self.state = State(
            inventory={
                "pan": Item(name="pan", price=500, stock=10),
                "knife": Item(name="knife", price=200, stock=15),
                "plate": Item(name="plate", price=100, stock=20),
            },
            cash=1000.0,
            last_action="reset",
            done=False
        )
        return self.state

    def state_fn(self):
        return self.state

    def step(self, action: dict):
        reward = 0.0
        done = False

        item_name = action.get("item")

        if item_name not in self.state.inventory:
            return self.state, -1.0, False, {"error": "invalid item"}

        item = self.state.inventory[item_name]

        if action["type"] == "sell":
            qty = action.get("quantity", 1)

            if item.stock >= qty:
                revenue = qty * item.price
                item.stock -= qty
                self.state.cash += revenue
                reward = revenue / 100
            else:
                reward = -2.0

        elif action["type"] == "restock":
            qty = action.get("quantity", 1)
            cost = qty * item.price * 0.5

            if self.state.cash >= cost:
                item.stock += qty
                self.state.cash -= cost
                reward = 1.0
            else:
                reward = -1.5

        elif action["type"] == "change_price":
            new_price = action.get("price", item.price)
            if new_price > 0:
                item.price = new_price
                reward = 0.5

        if self.state.cash > 5000:
            done = True
            reward += 10

        self.state.last_action = action["type"]
        self.state.done = done

        return self.state, reward, done, {}