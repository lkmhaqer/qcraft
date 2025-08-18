## First implementation thoughts

Given our tasks run in parallel, our total task time should be equal
to the sum of longest chain of dependant tasks. We need to assemble the tasks into lists of possible execution. We'll refer to these as task chains. If a task has multiple dependencies, it may end up in multiple task chains. Once we have all of our task chains, we just need to sum their estimated durations, and the longest one should be the total execution time.

(author's note: Plotted this out functionally at first, with a plan to add objects as appropriate to clean up readability a bit.)

When it comes to execution, we need to keep a global state of completed jobs, that will signal to execution if all dependencies are met. Since Python is singlethreaded under normal execution, we need to bring in the threading library to help run our task chains concurrently.

User input has some safety, but could use some improvement. We have safety around the task duration by casting it to int(). We could put some checking in place to ensure task names have suitable charaters in them, are approprate length, and other validations. We could also do some more validation around dependencies, however complicated we want to make it.

We have two tests written, to cover our line text parsing function. This could be expanded to cover any code we want to change, and ensure consistent behaviour.

## Limitations

* We currently cast duration as an integer, meaning we are only calcuating values to the closest second. If we wanted more precision we could migrate to float values.
* Our task list must be ordered such that any tasks with dependencies, appear after the task they are dependent on.
* Currently an empty dependency list is represented by a list with a single empty string. Probably a bit cleaner to have this be None.

## Usage

This app was built with Python, and currently only uses standard libraries. No requirements or packages needed, although somewhat
modern python is a good idea. This was written with 3.10.13.

```
usage: qcraft [-h] [--execute] [--timeit] input_file

positional arguments:
  input_file  A common separated value file with tasks to run.

options:
  -h, --help  show this help message and exit
  --execute   Execute the tasks, after validating and estimating.
  --timeit    Display the difference between expected and actual runtime.
```

Code can be tested with the test python file:

```
(qcraft) user@devbox-00:~/qcraft$ python test.py
..
----------------------------------------------------------------------
Ran 2 tests in 0.001s

OK
```