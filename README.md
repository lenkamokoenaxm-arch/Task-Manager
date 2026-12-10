# Task Manager (Python)

A simple command-line Task Manager built with Python. It allows users to create, view, update, and delete tasks, with task information stored in a JSON file for persistence between program sessions.

## Project URL
https://github.com/lenkamokoenaxm-arch/Task-Manager.git

## Features

- **Add Tasks:** Create tasks with an ID, description, completion status, and timestamps.
- **View Tasks:** Display all saved tasks and their details.
- **Update Tasks:** Change a task's status to `Done` or `in Progress`.
- **Delete Tasks:** Remove tasks from the task list.
- **Data Persistence:** Store and retrieve tasks using JSON.

## Technologies Used

- Python
- JSON
- `datetime` – Records task creation and update timestamps.
- `pathlib` – Handles file paths.

## How to Run

1. Clone this repository.
2. Make sure Python 3 is installed.
3. Run the program from your terminal:

   `python "Task Manager.py"`

4. Use the menu to select an operation:
   - 1 – Add Task
   - 2 – View Tasks
   - 3 – Update Task
   - 4 – Delete Task
   - 5 – Quit

## Data Storage

Tasks are stored in `Task Manager.json`. The program loads existing tasks when it starts and saves changes to the JSON file when tasks are added, updated, or deleted.

## Project Purpose

This project was developed to practise Python fundamentals, including functions, lists, dictionaries, loops, conditional statements, exception handling, file handling, and JSON data serialization.
