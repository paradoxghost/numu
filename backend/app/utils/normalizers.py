from __future__ import annotations

import hashlib
import re
from datetime import datetime
from typing import Any, Dict, List

from app.schemas.models import Learner, ProviderProgress

CANONICAL_CHANNELS = {
    "universities": "Universities",
    "university": "Universities",
    "syndicates": "Syndicates",
    "syndicate": "Syndicates",
    "public sector": "Public Sector",
    "public-sector": "Public Sector",
    "public": "Public Sector",
    "ngos": "NGOs",
    "ngo": "NGOs",
    "employers": "Employers",
    "employer": "Employers",
}

TRACK_ALIASES = {
    "ai fundamentals": "AI Fundamentals",
    "genai": "GenAI",
    "data ethics": "Data Ethics",
    "automation": "Automation",
    "cloud basics": "Cloud Basics",
    "cybersecurity": "Cybersecurity",
}

REGION_ALIASES = {
    "beirut": "Beirut",
    "mount lebanon": "Mount Lebanon",
    "north": "North",
    "south": "South",
    "bekaa": "Bekaa",
    "nabatieh": "Nabatieh",
    "akkar": "Akkar",
    "baalbek-hermel": "Baalbek-Hermel",
}


def clean_text(value: Any, default: str = "Unknown") -> str:
    if value is None:
        return default
    text = str(value).strip()
    text = re.sub(r"\s+", " ", text)
    return text if text else default


def title_norm(value: Any, default: str = "Unknown") -> str:
    return clean_text(value, default).title()


def normalize_channel(value: Any) -> str:
    cleaned = clean_text(value).lower()
    return CANONICAL_CHANNELS.get(cleaned, title_norm(value))


def normalize_track(value: Any) -> str:
    cleaned = clean_text(value).lower()
    return TRACK_ALIASES.get(cleaned, title_norm(value))


def normalize_region(value: Any) -> str:
    cleaned = clean_text(value).lower()
    return REGION_ALIASES.get(cleaned, title_norm(value))


def parse_timestamp(value: Any) -> datetime:
    text = clean_text(value)
    try:
        return datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        return datetime.utcnow()


def stable_learner_id(record: Dict[str, Any]) -> str:
    existing = record.get("learner_id") or record.get("student_id") or record.get("id")
    if existing:
        return clean_text(existing)

    basis = "|".join(
        [
            clean_text(record.get("email")),
            clean_text(record.get("phone")),
            clean_text(record.get("name")),
            clean_text(record.get("registration_timestamp")),
        ]
    )
    digest = hashlib.sha256(basis.encode("utf-8")).hexdigest()[:12]
    return f"learner-{digest}"


def normalize_learner(record: Dict[str, Any], provider_map: Dict[str, List[Dict[str, Any]]]) -> Learner:
    learner_id = stable_learner_id(record)
    provider_entries = [
        ProviderProgress(
            provider_name=title_norm(item.get("provider_name")),
            progress_percent=float(item.get("progress_percent", 0)),
            completion_status=title_norm(item.get("completion_status", "Not Started")),
            certificate_status=clean_text(item.get("certificate_status"), "N/A"),
        )
        for item in provider_map.get(learner_id, [])
    ]

    motivations = record.get("motivations", [])
    challenges = record.get("challenges", [])

    return Learner(
        learner_id=learner_id,
        name=title_norm(record.get("name")),
        email=clean_text(record.get("email"), ""),
        phone=clean_text(record.get("phone"), ""),
        age_range=clean_text(record.get("age_range")),
        employment_status=title_norm(record.get("employment_status")),
        job_level=title_norm(record.get("job_level")),
        industry=title_norm(record.get("industry")),
        years_of_experience=clean_text(record.get("years_of_experience")),
        channel=normalize_channel(record.get("channel")),
        entity_name=title_norm(record.get("entity_name")),
        selected_training_track=normalize_track(record.get("selected_training_track")),
        motivations=[title_norm(m) for m in motivations],
        challenges=[title_norm(c) for c in challenges],
        preferred_learning_format=title_norm(record.get("preferred_learning_format")),
        self_assessed_skill_level=title_norm(record.get("self_assessed_skill_level")),
        region=normalize_region(record.get("region")),
        city=title_norm(record.get("city")),
        registration_date=parse_timestamp(record.get("registration_timestamp")),
        provider_progress=provider_entries,
    )
