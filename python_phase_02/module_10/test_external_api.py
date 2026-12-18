from python_phase_02.module_10.external_api import get_user
from unittest.mock import patch
from requests.exceptions import Timeout
import pytest


def test_get_response():
    with patch("python_phase_02.module_10.external_api.requests.get") as mock_get:
        mock_response = mock_get.return_value
        mock_response.status_code = 200
        mock_response.json.return_value = {"id": 1, "name": "Ram"}
        assert get_user(1) == {"id": 1, "name": "Ram"}


def test_timeout():
    with patch("python_phase_02.module_10.external_api.requests.get") as mock_get:
        mock_get.side_effect = Timeout
        with pytest.raises(Timeout):
            get_user(1)


def test_not_found():
    with patch("python_phase_02.module_10.external_api.requests.get") as mock_get:
        mock_response = mock_get.return_value
        mock_response.status_code = 404

        assert get_user(1) is None


def test_malformed_json():
    with patch("python_phase_02.module_10.external_api.requests.get") as mock_get:
        mock_response = mock_get.return_value
        mock_response.status_code = 200
        mock_response.json.side_effect = ValueError("Invalid JSON")

        with pytest.raises(ValueError):
            get_user(1)
