import importlib
import sys
from unittest.mock import MagicMock

import numpy as np
import pytest


@pytest.fixture
def predict_module(monkeypatch):
    # Prevent the background thread from starting during import.
    monkeypatch.setattr(
        "threading.Thread.start",
        lambda self: None
    )

    sys.modules.pop("ml.predict", None)

    module = importlib.import_module("ml.predict")

    yield module

    sys.modules.pop("ml.predict", None)


def test_image_not_found(predict_module, monkeypatch):
    monkeypatch.setattr(
        predict_module.cv2,
        "imread",
        lambda path: None
    )

    result = predict_module.predict_food("missing.jpg")

    assert result == "Image not found"


def test_keras_model_is_preferred(predict_module, monkeypatch):
    monkeypatch.setattr(
        predict_module.os.path,
        "isfile",
        lambda path: path == predict_module._KERAS_PATH
    )

    result = predict_module._resolve_model_path()

    assert result == predict_module._KERAS_PATH


def test_h5_model_is_used_when_keras_missing(predict_module, monkeypatch):
    monkeypatch.setattr(
        predict_module.os.path,
        "isfile",
        lambda path: path == predict_module._H5_PATH
    )

    result = predict_module._resolve_model_path()

    assert result == predict_module._H5_PATH


def test_no_model_file_returns_none(predict_module, monkeypatch):
    monkeypatch.setattr(
        predict_module.os.path,
        "isfile",
        lambda path: False
    )

    result = predict_module._resolve_model_path()

    assert result is None


def test_model_availability_requires_both_files(predict_module, monkeypatch):
    monkeypatch.setattr(
        predict_module,
        "_resolve_model_path",
        lambda: predict_module._KERAS_PATH
    )
    monkeypatch.setattr(
        predict_module.os.path,
        "isfile",
        lambda path: path == predict_module.CLASS_NAMES_PATH
    )

    assert predict_module.is_model_available() is True


def test_model_unavailable_raises_error(predict_module, monkeypatch):
    monkeypatch.setattr(
        predict_module,
        "_resolve_model_path",
        lambda: None
    )

    with pytest.raises(FileNotFoundError):
        predict_module._load_model()


def test_low_confidence_returns_unknown_food(predict_module, monkeypatch):
    fake_model = MagicMock()
    fake_model.predict.return_value = np.array([[0.20, 0.25, 0.10]])

    monkeypatch.setattr(
        predict_module,
        "_load_model",
        lambda: (fake_model, ["Pizza", "Burger", "Sushi"])
    )
    monkeypatch.setattr(
        predict_module.cv2,
        "imread",
        lambda path: np.zeros((200, 200, 3), dtype=np.uint8)
    )

    result = predict_module.predict_food("food.jpg")

    assert result == ("Unknown Food", 25.0)


def test_successful_food_prediction(predict_module, monkeypatch):
    fake_model = MagicMock()
    fake_model.predict.return_value = np.array([[0.10, 0.85, 0.05]])

    monkeypatch.setattr(
        predict_module,
        "_load_model",
        lambda: (fake_model, ["Pizza", "Burger", "Sushi"])
    )
    monkeypatch.setattr(
        predict_module.cv2,
        "imread",
        lambda path: np.zeros((200, 200, 3), dtype=np.uint8)
    )

    result = predict_module.predict_food("food.jpg")

    assert result == ("Burger", 85.0)


def test_prediction_preprocesses_image(predict_module, monkeypatch):
    fake_model = MagicMock()
    fake_model.predict.return_value = np.array([[0.90, 0.05, 0.05]])

    monkeypatch.setattr(
        predict_module,
        "_load_model",
        lambda: (fake_model, ["Pizza", "Burger", "Sushi"])
    )
    monkeypatch.setattr(
        predict_module.cv2,
        "imread",
        lambda path: np.zeros((200, 200, 3), dtype=np.uint8)
    )

    predict_module.predict_food("food.jpg")

    input_data = fake_model.predict.call_args[0][0]

    assert input_data.shape == (1, 128, 128, 3)
    assert input_data.dtype == np.float32
    assert input_data.min() >= 0
    assert input_data.max() <= 1