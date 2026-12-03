import importlib.util
from pathlib import Path
import subprocess
import sys
import unittest


SCRIPT = Path(__file__).with_name("02_translate.py")
spec = importlib.util.spec_from_file_location("translate_script", SCRIPT)
translate_script = importlib.util.module_from_spec(spec)
spec.loader.exec_module(translate_script)


class TranslateTests(unittest.TestCase):
    """Test translation of complete RNA coding sequences."""

    def test_standard_genetic_code(self):
        """Translate every standard codon, including all stop codons."""
        expected = (
            "FFLLSSSSYY**CC*W"
            "LLLLPPPPHHQQRRRR"
            "IIIMTTTTNNKKSSRR"
            "VVVVAAAADDEEGGGG"
        )
        bases = "UCAG"
        for index, amino_acid in enumerate(expected):
            codon = bases[index // 16] + bases[index // 4 % 4] + bases[index % 4]
            with self.subTest(codon=codon):
                result = translate_script.translate("AUG" + codon + "UAA")
                self.assertEqual(result, "M*" if amino_acid == "*" else "M" + amino_acid + "*")

    def test_lowercase_and_first_stop(self):
        """Accept lowercase and stop at the first in-frame stop codon."""
        self.assertEqual(translate_script.translate("augcgcuagauguaa"), "MR*")

    def test_invalid_sequences(self):
        """Reject missing, invalid, incomplete, or unterminated sequences."""
        for sequence in ("", "AUGNXUAA", "AUGA", "GCCUAA", "AUGGCC", "AUGUAAC"):
            with self.subTest(sequence=sequence):
                with self.assertRaises(ValueError):
                    translate_script.translate(sequence)

    def test_cli_reports_errors(self):
        """Report invalid input without a traceback."""
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "AUGGCC"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("stop codon", result.stderr)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
