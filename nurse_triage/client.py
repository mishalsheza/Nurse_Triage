# Copyright (c) Meta Platforms, Inc. and affiliates.
# All rights reserved.
#
# This source code is licensed under the BSD-style license found in the
# LICENSE file in the root directory of this source tree.

"""Nurse Triage Environment Client."""

from typing import Dict

from openenv.core import EnvClient
from openenv.core.client_types import StepResult
from openenv.core.env_server.types import State

from .models import NurseTriageAction, NurseTriageObservation


class NurseTriageEnv(
    EnvClient[NurseTriageAction, NurseTriageObservation, State]
):
    """
    Client for the Nurse Triage Environment.
    """

    def _step_payload(self, action: NurseTriageAction) -> Dict:
        """
        Convert NurseTriageAction to JSON payload for step message.
        """
        return {
            "action": action.action,
        }

    def _parse_result(self, payload: Dict) -> StepResult[NurseTriageObservation]:
        """
        Parse server response into StepResult[NurseTriageObservation].
        """
        obs_data = payload.get("observation", {})
        observation = NurseTriageObservation(
            patient=obs_data.get("patient", {}),
            done=payload.get("done", False),
            reward=payload.get("reward"),
            metadata=obs_data.get("metadata", {}),
        )

        return StepResult(
            observation=observation,
            reward=payload.get("reward"),
            done=payload.get("done", False),
        )

    def _parse_state(self, payload: Dict) -> State:
        """
        Parse server response into State object.
        """
        return State(
            episode_id=payload.get("episode_id"),
            step_count=payload.get("step_count", 0),
        )
