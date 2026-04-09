# Copyright (c) Meta Platforms, Inc. and affiliates.
# All rights reserved.
#
# This source code is licensed under the BSD-style license found in the
# LICENSE file in the root directory of this source tree.

"""
Nurse Triage Environment Implementation.
"""

from uuid import uuid4
import random

from openenv.core.env_server.interfaces import Environment
from openenv.core.env_server.types import State

try:
    from ..models import NurseTriageAction, NurseTriageObservation
except ImportError:
    from models import NurseTriageAction, NurseTriageObservation


class NurseTriageEnvironment(Environment):
    """
    Triage Nurse Simulator implementation.
    """

    SUPPORTS_CONCURRENT_SESSIONS: bool = True

    def __init__(self):
        """Initialize the nurse_triage environment."""
        self._state = State(episode_id=str(uuid4()), step_count=0)
        self._reset_count = 0
        self.current_patient = None
        self.correct_label = None

        self.cases = [
            {
                "patient": {
                    "age": 55,
                    "gender": "male",
                    "symptoms": ["chest pain", "sweating"],
                    "vitals": {"heart_rate": 110, "blood_pressure": "160/95", "temperature": 37.1, "oxygen_saturation": 92},
                    "history": ["hypertension"]
                },
                "label": "immediate"
            },
            {
                "patient": {
                    "age": 35,
                    "gender": "female",
                    "symptoms": ["fever", "cough"],
                    "vitals": {"heart_rate": 90, "blood_pressure": "120/80", "temperature": 38.5, "oxygen_saturation": 97},
                    "history": ["none"]
                },
                "label": "urgent"
            },
            {
                "patient": {
                    "age": 78,
                    "gender": "female",
                    "symptoms": ["mild symptoms", "confusion"],
                    "vitals": {"heart_rate": 115, "blood_pressure": "85/50", "temperature": 36.1, "oxygen_saturation": 88},
                    "history": ["dementia"]
                },
                "label": "immediate"
            }
        ]

    def reset(self) -> NurseTriageObservation:
        """
        Reset the environment.
        """
        self._state = State(episode_id=str(uuid4()), step_count=0)
        self._reset_count += 1
        
        # Use sequential selection based on reset_count
        case_idx = self._reset_count % len(self.cases)
        case = self.cases[case_idx]
        self.current_patient = case["patient"]
        self.correct_label = case["label"]

        return NurseTriageObservation(
            patient=self.current_patient,
            done=False,
            reward=0.1
        )

    def step(self, action: NurseTriageAction) -> NurseTriageObservation:  # type: ignore[override]
        """
        Execute a step in the environment by evaluating the triage decision.
        """
        self._state.step_count += 1

        # Handle both NurseTriageAction model and raw dict gracefully
        if hasattr(action, 'action'):
            pred_level = action.action.lower().strip()
        elif isinstance(action, dict):
            pred_level = action.get('action', '').lower().strip()
        else:
            pred_level = str(action).lower().strip()
        true_level = self.correct_label
        
        level_map = {
            "immediate": 3,
            "urgent": 2,
            "non-urgent": 1
        }
        
        if pred_level not in level_map:
            reward = 0.1
        else:
            diff = abs(level_map[pred_level] - level_map[true_level])
            if diff == 0:
                reward = 0.9
            elif diff == 1:
                reward = 0.5
            else:
                reward = 0.1

        return NurseTriageObservation(
            patient=self.current_patient,
            done=True,
            reward=reward,
            metadata={"correct_label": self.correct_label, "step": self._state.step_count}
        )

    @property
    def state(self) -> State:
        """
        Get the current environment state.
        """
        return self._state
