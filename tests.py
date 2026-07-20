import unittest
from log_analyzer import analyze

class TestLogAnalyzer(unittest.TestCase):
    def test_analyze(self):
        log_file = 'test.log'
        with open(log_file, 'w') as file:
            file.write('2023-01-01 12:00:00 INFO This is an info log\n')
            file.write('2023-01-01 12:00:00 ERROR This is an error log\n')
            file.write('2023-01-01 12:00:00 WARNING This is a warning log\n')
        log_stats = analyze(log_file)
        self.assertEqual(log_stats['INFO'], 1)
        self.assertEqual(log_stats['ERROR'], 1)
        self.assertEqual(log_stats['WARNING'], 1)
        os.remove(log_file)

if __name__ == '__main__':
    unittest.main()