from services.recommendation_service import (
    calorie_recommendation,
    build_recommendations,
)


def test_daily_goal_not_set():
    result = calorie_recommendation(1800, is_daily=True, daily_goal=0)
    assert result == "Please set your daily calorie goal to receive personalized recommendations."


def test_high_daily_intake():
    result = calorie_recommendation(2800, is_daily=True, daily_goal=2000)
    assert result == "High calorie intake detected. Please consider lighter meals and exercise."


def test_exceeded_daily_goal():
    result = calorie_recommendation(2100, is_daily=True, daily_goal=2000)
    assert result == "You have exceeded your daily calorie goal. Try portion control."


def test_female_intake_below_minimum():
    result = calorie_recommendation(1100, is_daily=True, daily_goal=2000, gender="Female")
    assert "below the recommended minimum (1200 kcal)" in result


def test_male_intake_below_minimum():
    result = calorie_recommendation(1400, is_daily=True, daily_goal=2000, gender="Male")
    assert "below the recommended minimum (1500 kcal)" in result


def test_intake_slightly_under_goal():
    result = calorie_recommendation(1600, is_daily=True, daily_goal=2000, gender="Male")
    assert result.startswith("You're a bit under your calorie goal.")


def test_healthy_daily_intake():
    result = calorie_recommendation(1900, is_daily=True, daily_goal=2000)
    assert result == "Healthy calorie intake level. Keep up the good work!"


def test_low_calorie_food():
    result = calorie_recommendation(120)
    assert result == "Low calorie item. Good choice for lighter meals."


def test_moderate_calorie_food():
    result = calorie_recommendation(200)
    assert result == "Moderate calorie item. Maintain a balanced diet."


def test_high_calorie_food():
    result = calorie_recommendation(350)
    assert result == "High calorie item. Reduce portion size or balance with lighter meals."


def test_build_recommendations_without_alerts():
    result = build_recommendations(1900, is_daily=True, daily_goal=2000)
    assert result == [{
        "source": "rule_based",
        "message": "Healthy calorie intake level. Keep up the good work!"
    }]


def test_build_recommendations_with_alerts():
    alerts = [
        {"type": "frequent_snacking", "message": "Frequent snacking detected."},
        {"message": "Your weekend intake is higher."}
    ]

    result = build_recommendations(
        1900, is_daily=True, daily_goal=2000, alerts=alerts
    )

    assert len(result) == 3
    assert result[1] == {
        "source": "frequent_snacking",
        "message": "Frequent snacking detected."
    }
    assert result[2] == {
        "source": "pattern_detection",
        "message": "Your weekend intake is higher."
    }


def test_build_recommendations_empty_alerts():
    result = build_recommendations(
        1900, is_daily=True, daily_goal=2000, alerts=[]
    )
    assert len(result) == 1