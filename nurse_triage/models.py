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

    action: str = Field(default="unknown", description="one of ['immediate', 'urgent', 'non-urgent']")


class NurseTriageObservation(Observation):
    """Observation from the Nurse Triage environment - patient details."""

    patient: Dict[str, Any] = Field(default_factory=dict, description="The patient JSON record")
    reward: float = Field(default=0.05, gt=0, lt=1, description="Reward strictly between 0 and 1")
