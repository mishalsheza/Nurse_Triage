# Copyright (c) Meta Platforms, Inc. and affiliates.
# All rights reserved.
#
# This source code is licensed under the BSD-style license found in the
# LICENSE file in the root directory of this source tree.

"""
Data models for the Nurse Triage Environment.
"""

from openenv.core.env_server.types import Action, Observation
from pydantic import Field
from typing import Dict, Any


class NurseTriageAction(Action):
    """Action for the Nurse Triage environment - classifying patient urgency."""

    action: str = Field(..., description="one of ['immediate', 'urgent', 'non-urgent']")


class NurseTriageObservation(Observation):
    """Observation from the Nurse Triage environment - patient details."""

    patient: Dict[str, Any] = Field(default_factory=dict, description="The patient JSON record")
    reward: float = Field(0.1, description="Reward on a scale of (0, 1)")
    done: bool = Field(False, description="Whether the episode is finished")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional environment metadata")
