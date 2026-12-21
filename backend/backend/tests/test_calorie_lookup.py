import pandas as pd
from ml import calorie_lookup

def test_known_food_fallback():
    calorie_lookup.df = None

    result = calorie_lookup.get_food_details("apple_pie")

    assert result == {
        "calories": 320,
        "protein": 3,
        "carbs": 43,
        "fat": 14
    }


def test_unknown_food_returns_default():
    calorie_lookup.df = None

    result = calorie_lookup.get_food_details("unknown_food")

    assert result == {
        "calories": 250,
        "protein": 10,
        "carbs": 30,
        "fat": 8
    }


def test_food_name_with_spaces():
    calorie_lookup.df = None

    result = calorie_lookup.get_food_details("apple pie")

    assert result["calories"] == 320


def test_csv_match_returns_nutrition():
    calorie_lookup.df = pd.DataFrame({
        "Dish Name": ["Chicken Curry"],
        "Calories": [350],
        "Protein (g)": [30],
        "Carbs (g)": [20],
        "Fat (g)": [15]
    })

    result = calorie_lookup.get_food_details("chicken curry")

    assert result == {
        "calories": 350,
        "protein": 30.0,
        "carbs": 20.0,
        "fat": 15.0
    }


def test_csv_without_match_uses_fallback():
    calorie_lookup.df = pd.DataFrame({
        "Dish Name": ["Rice"],
        "Calories": [200],
        "Protein": [4],
        "Carbs": [45],
        "Fat": [1]
    })

    result = calorie_lookup.get_food_details("apple_pie")

    assert result["calories"] == 320
