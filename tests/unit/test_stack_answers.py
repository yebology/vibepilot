import unittest

import helpers
import stack_answers


class StackAnswers(unittest.TestCase):
    def test_every_answer_must_be_filled(self):
        filled = "".join(f"- {name}: no\n" for name in stack_answers.ANSWERS)
        self.assertEqual(stack_answers.missing(filled), [])
        self.assertEqual(stack_answers.missing(filled.replace("- Login: no", "- Login:")), ["Login"])
        self.assertEqual(stack_answers.missing(filled.replace("- Login: no", "- Login: <yes or no>")), ["Login"])
        self.assertEqual(stack_answers.missing(""), list(stack_answers.ANSWERS))
