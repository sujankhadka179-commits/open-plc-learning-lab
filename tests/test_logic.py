import unittest

from openplc_learning_lab import next_run_command


class TestNextRunCommand(unittest.TestCase):
    def test_start_sets_run_command(self):
        self.assertTrue(next_run_command(True, True, False))

    def test_run_command_is_retained_after_start_release(self):
        self.assertTrue(next_run_command(True, False, True))

    def test_stop_condition_clears_run_command(self):
        self.assertFalse(next_run_command(False, False, True))

    def test_start_is_blocked_when_stop_condition_is_not_healthy(self):
        self.assertFalse(next_run_command(False, True, False))

    def test_restoring_stop_condition_does_not_restart_automatically(self):
        self.assertFalse(next_run_command(True, False, False))

    def test_all_inputs_must_be_boolean(self):
        with self.assertRaises(TypeError):
            next_run_command(1, False, False)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
