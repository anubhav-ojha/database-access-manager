

import os
import pytest
from unittest.mock import patch, MagicMock
import lambda_function

@pytest.fixture(autouse=True)
def set_env_vars(monkeypatch):
    monkeypatch.setenv("DB_HOST", "mock-host")
    monkeypatch.setenv("DB_USER", "mock-user")
    monkeypatch.setenv("DB_PASSWORD", "mock-pass")
    monkeypatch.setenv("DB_NAME", "mock-db")

def test_disable_user_success():
    with patch("pymysql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        event = {"target_user": "test_user", "action": "disable"}
        result = lambda_function.lambda_handler(event, None)

        assert result["status"] == "success"
        assert "disabled" in result["message"].lower()
        mock_cursor.execute.assert_called_once_with("ALTER USER 'test_user'@'%' ACCOUNT LOCK;")
        mock_conn.commit.assert_called_once()

def test_enable_user_success():
    with patch("pymysql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        event = {"target_user": "test_user", "action": "enable"}
        result = lambda_function.lambda_handler(event, None)

        assert result["status"] == "success"
        assert "enabled" in result["message"].lower()
        mock_cursor.execute.assert_called_once_with("ALTER USER 'test_user'@'%' ACCOUNT UNLOCK;")
        mock_conn.commit.assert_called_once()

def test_invalid_action():
    event = {"target_user": "test_user", "action": "delete"}
    result = lambda_function.lambda_handler(event, None)

    assert result["status"] == "error"
    assert "invalid action" in result["message"].lower()

def test_exception_handling():
    with patch("pymysql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_cursor.execute.side_effect = Exception("DB Error")
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        event = {"target_user": "test_user", "action": "disable"}
        result = lambda_function.lambda_handler(event, None)

        assert result["status"] == "error"
        assert "db error" in result["message"].lower()
