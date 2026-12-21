
import pytest

from ml import regression


@pytest.fixture
def mock_services(monkeypatch):
    monkeypatch.setattr(
        regression.tracking_service,
        "get_daily_history",
        lambda user_id, days: []
    )
    monkeypatch.setattr(
        regression.user_service,
        "get_daily_goal",
        lambda user_id: 2000
    )


def test_prediction_with_real_history(monkeypatch):
    monkeypatch.setattr(
        regression.tracking_service,
        "get_daily_history",
        lambda user_id, days: [
            {"total_calories": 1800},
            {"total_calories": 2000},
            {"total_calories": 2200}
        ]
    )

    result = regression.predict_future_calories(1, 1)

    assert result == 2400.0


def test_prediction_with_fallback_history(mock_services):
    result = regression.predict_future_calories(1, 1)

    assert isinstance(result, float)
    assert 500 <= result <= 8000


def test_prediction_respects_lower_limit(monkeypatch):
    monkeypatch.setattr(
        regression.tracking_service,
        "get_daily_history",
        lambda user_id, days: [
            {"total_calories": 100},
            {"total_calories": 100}
        ]
    )

    result = regression.predict_future_calories(1, 1)

    assert result == 500.0


def test_prediction_respects_upper_limit(monkeypatch):
    monkeypatch.setattr(
        regression.tracking_service,
        "get_daily_history",
        lambda user_id, days: [
            {"total_calories": 10000},
            {"total_calories": 12000}
        ]
    )

    result = regression.predict_future_calories(1, 1)

    assert result == 8000.0


def test_regression_metrics_with_real_history(monkeypatch):
    monkeypatch.setattr(
        regression.tracking_service,
        "get_daily_history",
        lambda user_id, days: [
            {"total_calories": 1800},
            {"total_calories": 2000},
            {"total_calories": 2200}
        ]
    )

    result = regression.evaluate_regression_metrics(1)

    assert result["has_real_data"] is True
    assert result["sample_size"] == 3
    assert result["mae"] == 0.0
    assert result["rmse"] == 0.0
    assert result["r2"] == 1.0


def test_regression_metrics_use_fallback(mock_services):
    result = regression.evaluate_regression_metrics(1)

    assert result["has_real_data"] is False
    assert result["sample_size"] == 6
    assert set(result.keys()) == {
        "mae", "rmse", "r2", "sample_size", "has_real_data"
    }
