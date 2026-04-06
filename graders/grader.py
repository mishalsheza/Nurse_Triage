def compute_reward(action: str, ground_truth: str) -> float:
    level_map = {
        "immediate": 3,
        "urgent": 2,
        "non-urgent": 1
    }
    
    if action not in level_map:
        return 0.0
    
    pred_level = level_map[action]
    true_level = level_map.get(ground_truth, -1)
    
    if true_level == -1:
        return 0.0
        
    diff = abs(pred_level - true_level)
    
    if diff == 0:
        return 1.0
    elif diff == 1:
        return 0.5
    else:
        return 0.0

class Grader:
    def __init__(self, ground_truth: str):
        self.ground_truth = ground_truth
        
    def grade(self, action: str) -> float:
        return compute_reward(action, self.ground_truth)
