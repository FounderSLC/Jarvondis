"""Lightweight personality configuration model."""

from dataclasses import dataclass


@dataclass
class Personality:
    tone: str = "witty"
    channel: str = "captain-log"
    kid_safe: bool = True
