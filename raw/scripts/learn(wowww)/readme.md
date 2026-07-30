# Projects >>>

1. To-Do (python)

* How to install?
  0. Install Kivy, Check "https://kivy.org/doc/stable/gettingstarted/installation.html" for tutorial how to.
  1. Download The 3 Files Or The Release Download (1.0).
  2. Unzip All The Files To Any Location Of Your Computer, But Recommended At `C:/Users/<USER>/Documents`.
  3. Open File `main.py` with `python3` using `python3 C:/<path>/main.py` on any terminal.

* How to use?
  1. Do all steps from install guide to install to-do list v1.0.
  2. Choose a name for the task to-do, and click `Add` button.
  3. Select the taskbox to toggle completed status, edit `tasks.json` to remove task.

* How it works?
  When u start `main.py` it tries to import `kivy config`, `json`, `os`, and other **kivy related** stuff, after that it creates two **classes**, CheckBoxLabel & ToDoRoot, CheckBoxLabel basically starts the program and CheckBoxLabel is for program configuration, sinide CheckBoxLabel we got 4 functions that are: `load_task`, `toggle_completed`, `add_task`, `save_task`; load_task is for loading saving tasks when program starts, it checks tasks.json file for any tasks, save_task is for saving tasks state *(true/false)* when toggled, add_task is for adding tasks to the tasks.json file when you click `Add` button, toggle_completed is ofor when you toggle a task state from true to false or false to true, after all that, the program loads itself using
  ```python
  if __name__ == "__main__":
    ToDoApp().run()
