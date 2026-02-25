from app.utils.normalizers import normalize_channel, normalize_region, normalize_track, stable_learner_id


def test_normalization_aliases() -> None:
    assert normalize_channel("university") == "Universities"
    assert normalize_region("mount lebanon") == "Mount Lebanon"
    assert normalize_track("genai") == "GenAI"


def test_stable_learner_id_from_raw_fields() -> None:
    record = {
        "name": "Alice",
        "email": "alice@example.com",
        "phone": "123",
        "registration_timestamp": "2024-01-01T00:00:00Z",
    }
    assert stable_learner_id(record).startswith("learner-")
