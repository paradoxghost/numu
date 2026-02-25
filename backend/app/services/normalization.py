from __future__ import annotations

import hashlib
from datetime import datetime
from typing import Any

from app.schemas.learner import LearnerRecord, ProviderStatus
from app.utils.date_utils import parse_dt
from app.utils.text_normalization import clean, clean_lower, ensure_list, title_case

FIELD_ALIASES = {
    "age_range": ["age_range", "age", "age range"],
    "employment_status": ["employment_status", "employment", "current employment status"],
    "job_level": ["job_level", "job seniority", "seniority"],
    "industry": ["industry", "sector"],
    "years_of_experience": ["years_of_experience", "experience", "years experience"],
    "channel": ["channel", "dissemination_channel", "how did you hear"],
    "entity_name": ["entity_name", "organization", "university", "employer", "partner entity"],
    "selected_training_track": ["selected_training_track", "track", "training track", "area_of_interest"],
    "motivations": ["motivations", "motivation", "why are you joining"],
    "preferred_learning_format": ["preferred_learning_format", "learning format", "format"],
    "self_assessed_skill_level": ["self_assessed_skill_level", "skill_level", "self rating"],
    "reported_challenges": ["reported_challenges", "challenges", "barriers"],
    "student_id": ["student_id", "learner_id", "participant_id"],
}

CHANNEL_MAP = {
    "university": "Universities",
    "universities": "Universities",
    "syndicate": "Syndicates",
    "syndicates": "Syndicates",
    "public sector": "Public Sector",
    "ngo": "NGOs",
    "ngos": "NGOs",
    "employer": "Employers",
    "employers": "Employers",
}


class NormalizationService:
    def __init__(self, provider_records: list[dict]) -> None:
        provider_map: dict[str, list[ProviderStatus]] = {}
        for p in provider_records:
            pid = clean(p.get("learner_id"), "")
            if not pid:
                continue
            provider_map.setdefault(pid, []).append(ProviderStatus(**p))
        self.provider_map = provider_map

    def _alias_lookup(self, responses: dict[str, Any], key: str) -> Any:
        aliases = FIELD_ALIASES.get(key, [key])
        lowered = {clean_lower(k): v for k, v in responses.items()}
        for alias in aliases:
            if clean_lower(alias) in lowered:
                return lowered[clean_lower(alias)]
        return None

    def _infer_channel(self, explicit_channel: str, utm_source: str, entity_name: str) -> str:
        c = clean_lower(explicit_channel)
        if c in CHANNEL_MAP:
            return CHANNEL_MAP[c]
        source = clean_lower(utm_source)
        entity = clean_lower(entity_name)
        if "univ" in source or "university" in entity:
            return "Universities"
        if "synd" in source:
            return "Syndicates"
        if "gov" in source or "public" in source:
            return "Public Sector"
        if "ngo" in source:
            return "NGOs"
        if "employer" in source or "company" in source:
            return "Employers"
        return title_case(explicit_channel, "Other")

    def _stable_learner_id(self, response: dict[str, Any], answers: dict[str, Any]) -> str:
        explicit = self._alias_lookup(answers, "student_id")
        if explicit:
            return clean(explicit)
        email = clean(response.get("respondent_email"), "")
        if email:
            digest = hashlib.sha256(email.lower().encode("utf-8")).hexdigest()[:12]
            return f"email-{digest}"
        rid = clean(response.get("id"), "")
        digest = hashlib.sha256(rid.encode("utf-8")).hexdigest()[:12]
        return f"resp-{digest}"

    def normalize(self, response: dict[str, Any], default_survey_id: str | None = None) -> LearnerRecord:
        answers = response.get("responses") or {}
        created = parse_dt(response.get("created_at")) or datetime.utcnow()
        updated = parse_dt(response.get("updated_at")) or created

        channel_raw = clean(self._alias_lookup(answers, "channel"), "Other")
        entity = title_case(self._alias_lookup(answers, "entity_name"), "Unknown Entity")
        utm_source = clean(response.get("utm_source"), "")

        learner_id = self._stable_learner_id(response, answers)

        record = LearnerRecord(
            learner_id=learner_id,
            source_response_id=clean(response.get("id")),
            survey_id=clean(response.get("survey_id") or default_survey_id),
            respondent_name=title_case(response.get("respondent_name"), "Unknown"),
            respondent_email=clean(response.get("respondent_email"), ""),
            respondent_phone=clean(response.get("respondent_phone"), ""),
            age_range=clean(self._alias_lookup(answers, "age_range")),
            employment_status=title_case(self._alias_lookup(answers, "employment_status")),
            job_level=title_case(self._alias_lookup(answers, "job_level")),
            industry=title_case(self._alias_lookup(answers, "industry")),
            years_of_experience=clean(self._alias_lookup(answers, "years_of_experience")),
            channel=self._infer_channel(channel_raw, utm_source, entity),
            entity_name=entity,
            utm_source=utm_source,
            utm_medium=clean(response.get("utm_medium"), ""),
            utm_campaign=clean(response.get("utm_campaign"), ""),
            selected_training_track=title_case(self._alias_lookup(answers, "selected_training_track")),
            motivations=[title_case(x) for x in ensure_list(self._alias_lookup(answers, "motivations"))],
            preferred_learning_format=title_case(self._alias_lookup(answers, "preferred_learning_format")),
            self_assessed_skill_level=title_case(self._alias_lookup(answers, "self_assessed_skill_level")),
            reported_challenges=[title_case(x) for x in ensure_list(self._alias_lookup(answers, "reported_challenges"))],
            geo_country=title_case(response.get("geo_country"), "Lebanon"),
            geo_region=title_case(response.get("geo_region"), "Unknown"),
            geo_city=title_case(response.get("geo_city"), "Unknown"),
            normalized_region=title_case(response.get("geo_region"), "Unknown"),
            normalized_city=title_case(response.get("geo_city"), "Unknown"),
            submission_status=clean(response.get("submission_status"), "completed"),
            created_at=created,
            updated_at=updated,
            raw_answers=answers,
            provider_status=self.provider_map.get(learner_id, []),
        )
        return record
