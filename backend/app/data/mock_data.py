from __future__ import annotations

from datetime import datetime, timedelta
from random import Random


def generate_mock_survey_api_payload(seed: int = 7, n: int = 220) -> dict:
    rng = Random(seed)
    channels = {
        "Universities": ["USJ", "AUB", "Lebanese University", "NDU"],
        "Syndicates": ["Order of Engineers", "Bar Association"],
        "Public Sector": ["Ministry of Education", "OMSAR", "Municipality Network"],
        "NGOs": ["arcenciel", "Nusaned", "LebNet"],
        "Employers": ["Murex", "Berytech", "Toters", "Bank Audi"],
    }
    regions = {
        "Beirut": ["Hamra", "Achrafieh"],
        "Mount Lebanon": ["Baabda", "Jounieh"],
        "North": ["Tripoli", "Zgharta"],
        "South": ["Saida", "Tyre"],
        "Bekaa": ["Zahle", "Baalbek"],
        "Akkar": ["Halba"],
    }
    tracks = ["AI Fundamentals", "GenAI", "Data Ethics", "Automation", "Cybersecurity"]
    motivations = ["Career transition", "Productivity", "Certification", "Public impact"]
    challenges = ["Time constraints", "Connectivity", "Language", "Device access"]
    survey_id = "mock-numu-survey-id"

    start = datetime(2026, 1, 1)
    responses = []

    for i in range(n):
        channel = rng.choice(list(channels.keys()))
        entity = rng.choice(channels[channel])
        region = rng.choices(list(regions.keys()), weights=[26, 22, 16, 14, 12, 10])[0]
        city = rng.choice(regions[region])
        created = start + timedelta(days=rng.randint(0, 55))
        response_id = f"resp-{i+1:04d}"
        responses.append(
            {
                "id": response_id,
                "survey_id": survey_id,
                "respondent_email": f"learner{i+1}@numu.lb",
                "respondent_phone": f"+961700{i:03d}",
                "respondent_name": f"Learner {i+1}",
                "responses": {
                    "age_range": rng.choice(["18-24", "25-34", "35-44", "45+"]),
                    "employment_status": rng.choice(["Student", "Employed", "Unemployed", "Freelancer"]),
                    "job_level": rng.choice(["Entry", "Mid", "Senior", "Manager"]),
                    "industry": rng.choice(["Education", "IT", "Finance", "Public Service"]),
                    "years_of_experience": rng.choice(["0-1", "2-4", "5-9", "10+"]),
                    "channel": channel,
                    "entity_name": entity,
                    "selected_training_track": rng.choice(tracks),
                    "motivations": rng.sample(motivations, k=rng.randint(1, 2)),
                    "preferred_learning_format": rng.choice(["Online", "Hybrid", "In-person"]),
                    "self_assessed_skill_level": rng.choice(["Beginner", "Intermediate", "Advanced"]),
                    "reported_challenges": rng.sample(challenges, k=rng.randint(1, 2)),
                },
                "submission_status": "completed",
                "utm_source": channel.lower().replace(" ", "-"),
                "utm_medium": "campaign",
                "utm_campaign": "numu-2026",
                "geo_country": "Lebanon",
                "geo_region": region,
                "geo_city": city,
                "created_at": created.isoformat() + "Z",
                "updated_at": (created + timedelta(hours=2)).isoformat() + "Z",
            }
        )

    return {
        "responses": responses,
        "last_response_date": max(r["updated_at"] for r in responses),
        "survey_id": survey_id,
        "source": "mock",
    }


def generate_mock_provider_records(seed: int = 11, n: int = 250) -> list[dict]:
    rng = Random(seed)
    out = []
    for i in range(n):
        for provider in ["Microsoft", "Oracle"]:
            if rng.random() < 0.72:
                pct = rng.randint(0, 100)
                out.append(
                    {
                        "learner_id": f"email-{__import__('hashlib').sha256(f'learner{i+1}@numu.lb'.encode()).hexdigest()[:12]}",
                        "provider_name": provider,
                        "progress_percent": pct,
                        "completion_status": "completed" if pct >= 100 else ("in_progress" if pct > 0 else "not_started"),
                        "certificate_status": "issued" if pct >= 100 and rng.random() < 0.7 else "not_issued",
                        "last_activity_at": (datetime(2026, 2, 1) + timedelta(days=rng.randint(0, 20))).isoformat() + "Z",
                    }
                )
    return out
