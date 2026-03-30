def easy_task(state):
    return state.cash > 1500

def medium_task(state):
    return state.cash > 3000 and state.inventory["pan"].stock > 5

def hard_task(state):
    return (
        state.cash > 5000 and
        all(item.stock > 5 for item in state.inventory.values())
    )


def grader(task_fn, state):
    return 1.0 if task_fn(state) else 0.0