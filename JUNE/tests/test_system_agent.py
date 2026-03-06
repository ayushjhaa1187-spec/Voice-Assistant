import unittest
from unittest.mock import patch, MagicMock
from JUNE.agents.system_agent import SystemAgent
import os

class TestSystemAgent(unittest.TestCase):
    def setUp(self):
        self.agent = SystemAgent()

    def test_run_command_success(self):
        result = self.agent.run_command("echo hello")
        self.assertIn("hello", result)

    def test_run_command_with_spaces(self):
        result = self.agent.run_command("echo 'hello world'")
        self.assertIn("hello world", result)

    def test_run_command_injection_prevention(self):
        if os.path.exists("pwned_test"):
            os.remove("pwned_test")

        self.agent.run_command("echo hello; touch pwned_test")
        self.assertFalse(os.path.exists("pwned_test"))

    @patch('platform.system')
    def test_open_app_windows(self, mock_system):
        mock_system.return_value = "Windows"
        with patch('os.startfile', create=True) as mock_startfile:
            self.agent.open_app("notepad")
            mock_startfile.assert_called_once_with("notepad")

    @patch('platform.system')
    @patch('subprocess.Popen')
    def test_open_app_mac(self, mock_popen, mock_system):
        mock_system.return_value = "Darwin"
        self.agent.open_app("Notes")
        mock_popen.assert_called_once_with(["open", "-a", "Notes"])

    @patch('platform.system')
    @patch('subprocess.Popen')
    def test_open_app_linux(self, mock_popen, mock_system):
        mock_system.return_value = "Linux"
        self.agent.open_app("ls")
        mock_popen.assert_called_once_with(["ls"])

if __name__ == "__main__":
    unittest.main()
