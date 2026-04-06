from typing import Any, Dict, Optional, Tuple
from env.models import Patient
from graders.grader import Grader

class TriageEnv:
    def __init__(self, task_cases: list[dict]):
        """
        task_cases is a list of dicts with 'patient' (Patient instance)
        and 'ground_truth' (string).
        """
        self.task_cases = task_cases
        self.current_case_idx = -1
        self.current_patient: Optional[Patient] = None
        self.current_grader: Optional[Grader] = None
        self.done = True
        
    def reset(self, case_idx: Optional[int] = None) -> dict: # OpenEnv usually returns observation string/dict on reset
        if case_idx is not None:
            self.current_case_idx = case_idx
        else:
            self.current_case_idx = (self.current_case_idx + 1) % len(self.task_cases)
            
        case_data = self.task_cases[self.current_case_idx]
        self.current_patient = case_data["patient"]
        self.current_grader = Grader(ground_truth=case_data["ground_truth"])
        self.done = False
        
        return self.state()

    def state(self) -> dict:
        if self.current_patient is None:
            return {}
        return self.current_patient.model_dump()

    def step(self, action: str) -> Tuple[dict, float, bool, dict]:
        if self.done:
            raise RuntimeError("Episode already done, please call reset()")
            
        action = action.lower().strip()
        reward = self.current_grader.grade(action)
        self.done = True
        
        info = {
            "ground_truth": self.current_grader.ground_truth,
            "reward": reward
        }
        
        # After taking an action, next_state can be the same state or empty depending on design.
        # Returning current state to maintain consistency with classification tasks
        return self.state(), reward, self.done, info
