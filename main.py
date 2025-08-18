"""
file: main.py
author: Charles van Niman <charles@meowr.co>
"""

import argparse
import threading
import time
import random


def setup_args():
  """Fetch and parse our command line arguments with argparse."""
  parser = argparse.ArgumentParser("qcraft")
  parser.add_argument(
    "--execute",
    help="Execute the tasks, after validating and estimating.",
    action="store_true"
  )
  parser.add_argument(
    "--timeit",
    help="Display the difference between expected and actual runtime.",
    action="store_true"
  )
  parser.add_argument(
    "input_file",
    help="A common separated value file with tasks to run.",
    type=str
  )

  return parser.parse_args()

def get_input_file(input_file):
  """Attempt to read our tasks file.

  Returns:
      list: A list of strings, each one a single line of our file.
  """
  with open(input_file) as csvfile:
    return csvfile.read().splitlines()


def parse_tasks(file_lines):
  """Take a list of lines from our task file, and split it into a useful
  dictionary format. We use this opportunity to cast the duration as an
  integer, and to pack all remaining columns after the first two, into our
  dependencies value.

  Args:
      file_lines (list): A list of comma seperated values.

  Returns:
      list: A list of dictionaries containing key=value data.
  """
  all_tasks = []

  for row in file_lines:
    data = row.split(",")
    all_tasks.append(
      {
        "task": data[0],
        "duration": int(data[1]),
        "dependencies": data[2:]
      }
    )

  return all_tasks


def generate_task_chains(raw_tasks):
  """Take our raw collection of single tasks, and build chains of tasks
  that must be done in a specific order.

  Args:
      raw_tasks (list): A list of dictionaries with each tasks name,
      duration and dependencies.

  Returns:
      list: A list of Task Chains that dictate order of work.
  """
  task_chains_list = []

  for task in raw_tasks:
    """Loop through our task list. Any task with no dependencies will
    start a new task chain. If a task has dependencies, we loop through
    each dependency, and search for it's existing task chain. Then
    append the task to that existing chain."""
    if task['dependencies'] == ['']:
      task_chains_list.append([task])
    else:
      for depend in task['dependencies']:
        for task_chain in task_chains_list:
          for a_task in task_chain:
            if depend == a_task['task']:
              task_chain.append(task)

  return task_chains_list


def estimate_task_chain_runtime(task_chain):
  """Take a task chain, and return the sum of all it's tasks' duration.

  Args:
      task_chain (list): A list of task dictionaries

  Returns:
      int: The amount of time in seconds, the chain will take to run.
  """
  chain_duration = 0
  for task in task_chain:
    chain_duration = chain_duration + task['duration']
  return chain_duration


def estimate_total_runtime(task_chains_list):
  """Take a list of task chain dictionaries and find the longest estimated
  duration amoung them.

  Args:
      task_chains_list (list): A list of Task Chains that dictate order of
      work.

  Returns:
      int: The amount of time in seconds, we expect it will take to run
      all of the tasks.
  """
  expected_runtime = 0
  for chain in task_chains_list:
    chain_duration = estimate_task_chain_runtime(chain)
    if chain_duration > expected_runtime:
      expected_runtime = chain_duration

  return expected_runtime


def execute_task_chains(task_chains):
  """Take a list of tasks, and execute them in order."""
  completed_jobs = []
  running_jobs = []
  start = time.time()

  for chain in task_chains:
    for task in chain:
      if task['dependencies'] != [''] and \
      not all(x in completed_jobs for x in task['dependencies']):
        print(f"Skipping {task['task']}, it depends on a previous task.")
      else:
        print(f"Scheduling {task['task']} now...")
        job = threading.Thread(
          target=run_task,
          args=(task['duration'],task['task'])
        )
        job.start()
        running_jobs.append(job)
        completed_jobs.append(task['task'])

  for job in running_jobs:
    job.join()

  end = time.time()
  return end - start


def run_task(duration, name):
  """A simple function to 'execute' our tasks. We add a random second to
  keep it interesting."""
  print(f"Running {name} now...")
  time.sleep(duration + random.randint(0, 1))


if __name__ == "__main__":
  args = setup_args()
  file_lines = get_input_file(args.input_file)
  raw_tasks = parse_tasks(file_lines)
  task_chains = generate_task_chains(raw_tasks)
  total_runtime = estimate_total_runtime(task_chains)

  print(f"Longest task list has a {total_runtime} second estimated time.")

  if args.execute:
    timeit = int(execute_task_chains(task_chains))
    if args.timeit:
      timediff = total_runtime - timeit
      print(f"Estimated runtime [{total_runtime}] - Actual runtime [{timeit}] = {timediff}s")
