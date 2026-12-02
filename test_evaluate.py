import unittest

import pandas as pd

from evaluate import evaluate


class EvaluateTest(unittest.TestCase):
    def test_reference_case_has_ones_and_accuracy_half(self):
        predictions = pd.DataFrame(
            {
                "y_true": [0, 0, 1, 1],
                "y_pred": [0, 1, 0, 1],
            }
        )
        result = evaluate(predictions)

        self.assertEqual(result["confusion_matrix"]["values"], [[1, 1], [1, 1]])
        self.assertEqual(result["accuracy"], 0.5)


if __name__ == "__main__":
    unittest.main()
