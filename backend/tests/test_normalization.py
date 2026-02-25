from app.services.normalization import NormalizationService


def test_dynamic_alias_mapping_and_id() -> None:
    normalizer = NormalizationService([])
    response = {
        "id": "resp-1",
        "survey_id": "s1",
        "respondent_email": "person@example.com",
        "respondent_name": "john",
        "responses": {
            "Age Range": "25-34",
            "employment": "employed",
            "training track": "genai",
            "barriers": ["time constraints"],
        },
        "created_at": "2026-01-01T00:00:00Z",
        "updated_at": "2026-01-01T01:00:00Z",
    }
    rec = normalizer.normalize(response)
    assert rec.age_range == "25-34"
    assert rec.selected_training_track == "Genai"
    assert rec.reported_challenges == ["Time Constraints"]
    assert rec.learner_id.startswith("email-")
