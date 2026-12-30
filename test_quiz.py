import unittest
from unittest.mock import patch

import main


class QuizTests(unittest.TestCase):
    def test_question_bank(self):
        self.assertTrue(main.questions.QUESTIONS)
        for question in main.questions.QUESTIONS:
            with self.subTest(question=question.text):
                self.assertEqual(len(question.options), len(main.LETTERS))
                self.assertEqual(len(set(question.options)), len(question.options))
                self.assertIn(question.answer, question.options)

    @patch("main.clear_screen")
    @patch("builtins.print")
    @patch("main.random.shuffle", list.reverse)
    def test_scoring_with_reversed_answers(self, mock_print, mock_clear):
        for question in main.questions.QUESTIONS:
            for letter, option in zip(main.LETTERS, reversed(question.options)):
                with self.subTest(question=question.text, letter=letter):
                    responses = ["", "AB", letter.lower(), ""]
                    with patch("builtins.input", side_effect=responses):
                        result = main.ask_question(question, 1, 1, 0, "Tester")
                    self.assertEqual(result, option == question.answer)
