"""
file: test.py
author: Charles van Niman <charles@meowr.co>
"""


import unittest


from main import parse_tasks


class TestQcraft(unittest.TestCase):
  """Standard unittest Testcase"""
  def test_parse_tasks(self):
    """Here we test that given our raw line string is parsed into 
    the expected dict object."""
    test_data = [
      "task1,10,",
      "task2,10,task1", 
      "task3,10,task2"
    ]
    expected_data = [
      {"task": "task1", "duration": 10, "dependencies": [""]},
      {"task": "task2", "duration": 10, "dependencies": ["task1"]},
      {"task": "task3", "duration": 10, "dependencies": ["task2"]}
    ]
    result = parse_tasks(test_data)

    self.assertEqual(expected_data, result)

  def test_string_duration_tasks(self):
    """Here we test that an exception is throw if an invalid value is
    provided in the task duration column."""
    test_data = ["task1,FF,"]

    with self.assertRaises(ValueError):
      parse_tasks(test_data)


if __name__ == '__main__':
  unittest.main()
