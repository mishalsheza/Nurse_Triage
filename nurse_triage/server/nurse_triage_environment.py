# Copyright (c) Meta Platforms, Inc. and affiliates.
# All rights reserved.
#
# This source code is licensed under the BSD-style license found in the
# LICENSE file in the root directory of this source tree.

"""
Nurse Triage Environment Implementation.
"""

from uuid import uuid4

from openenv.core.env_server.interfaces import Environment
from openenv.core.env_server.types import State

try:
    from ..models import NurseTriageAction, NurseTriageObservation
except ImportError:
    from models import NurseTriageAction, NurseTriageObservation


# ── Module-level singleton state ──────────────────────────────────────────────
# OpenEnv's HTTP server creates a fresh environment instance for EVERY request,
# so instance attributes set in reset() are invisible to the next step() call.
# We persist shared state here so both calls see the same data.
_CASES = [
    {
        "patient": {
            "age": 55,
            "gender": "male",
            "symptoms": ["chest pain", "sweating"],
            "vitals": {"heart_rate": 110, "blood_pressure": "160/95",
                       "temperature": 37.1, "oxygen_saturation": 92},
            "history": ["hypertension"],
        },
        "label": "immediate",
    },
    {
        "patient": {
            "age": 35,
            "gender": "female",
            "symptoms": ["fever", "cough"],
            "vitals": {"heart_rate": 90, "blood_pressure": "120/80",
                       "temperature": 38.5, "oxygen_saturation": 97},
            "history": ["none"],
        },
        "label": "urgent",
    },
    {
        "patient": {
            "age": 78,
            "gender": "female",
            "symptoms": ["mild symptoms", "confusion"],
            "vitals": {"heart_rate": 115, "blood_pressure": "85/50",
                       "temperature": 36.1, "oxygen_saturation": 88},
            "history": ["dementia"],
        },
        "label": "immediate",
    },
]

_state_store: dict = {
    "reset_count": 0,
    "current_patient": _CASES[0]["patient"],
    "correct_label": _CASES[0]["label"],
}
# ─────────────────────────────────────────────────────────────────────────────


class NurseTriageEnvironment(Environment):
    """
    Triage Nurse Simulator implementation.
    """

    SUPPORTS_CONCURRENT_SESSIONS: bool = True

    def __init__(self):
        """Initialize the nurse_triage environment."""
        self._state = State(episode_id=str(uuid4()), step_count=0)

    def reset(self) -> NurseTriageObservation:
        """
        Reset the environment. Advances to the next patient case sequentially.
        """
        self._state = State(episode_id=str(uuid4()), step_count=0)
        _state_store["reset_count"] += 1
        case_idx = _state_store["reset_count"] % len(_CASES)
        case = _CASES[case_idx]
        _state_store["current_patient"] = case["patient"]
        _state_store["correct_label"] = case["label"]

        return NurseTriageObservation(
            patient=_state_store["current_patient"],
            done=False,
            reward=0.05,
        )

    def step(self, action: NurseTriageAction) -> NurseTriageObservation:  # type: ignore[override]
        """
        Execute a step in the environment by evaluating the triage decision.
        """
        self._state.step_count += 1

        # Read persisted state (set by reset() possibly in a different instance)
        current_patient = _state_store.get("current_patient", _CASES[0]["patient"])
        true_level = _state_store.get("correct_label", _CASES[0]["label"])

        try:
            # Handle both NurseTriageAction model and raw dict gracefully
            if hasattr(action, "action") and action.action is not None:
                pred_level = str(action.action).lower().strip()
            elif isinstance(action, dict):
                pred_level = str(action.get("action", "")).lower().strip()
            else:
                pred_level = str(action).lower().strip()
        except Exception:
            pred_level = "unknown"

        level_map = {"immediate": 3, "urgent": 2, "non-urgent": 1}

        if pred_level not in level_map:
            reward = 0.1
        else:
            diff = abs(level_map[pred_level] - level_map[true_level])
            if diff == 0:
                reward = 0.85
            elif diff == 1:
                reward = 0.5
            else:
                reward = 0.1

        return NurseTriageObservation(
            patient=current_patient,
            done=True,
            reward=reward,
            metadata={"correct_label": true_level, "step": self._state.step_count},
        )

    @property
    def state(self) -> State:
        """
        Get the current environment state.
        """
        return self._state
