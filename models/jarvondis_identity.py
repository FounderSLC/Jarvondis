"""Data models for Jarvondis identity and personality."""

from dataclasses import dataclass


@dataclass
class JarvondisIdentity:
    identity_id: str
    lineage_tag: str = "Space-LEAF-Jarvondis"
    model_version: str = "3.0"
    persona_tag: str = "guardian-companion"
    sovereignty_scope: str = "local-first"
    environment_tag: str = "panther-os"
    schema_version: str = "1.0"
