# To-Do Management Module (Odoo 19)

## 📌 Overview

This is a custom **Odoo 19** module named `todo_management` that allows users to manage their tasks in a **To-Do List** style.  
The module provides **list, form, and search views** to manage tasks efficiently.

---

## 🚀 Features

### ✅ To-Do Model

- Created a new model: `todo.task` to represent tasks.
- Fields included:
  - **Task Name** (Char)
  - **Assign To** (Many2one – res.partner)
  - **Description** (Text)
  - **Due Date** (Date)
  - **Status** (Selection: New, In Progress, Completed)

---

### 📋 List View

- Added a menu item under the **"To-Do"** menu named **"All Tasks"**.
- Designed a list view to display all tasks with their key information.

---

### 📝 Form View

- Created a form view for the `todo.task` model to add and edit tasks.
- Included fields:
  - Task Name
  - Assign To
  - Description
  - Due Date
  - Status

---

### 🔍 Search View

- Added a search view for filtering and grouping tasks:
  - Group By: **Assign To, Status, Due Date**
  - Search by: **Task Name, Assign To**
- Added **Status filters** for better task tracking.

---

## 📂 Module Structure

todo_management/
│── models/
│ └── todo_task.py
│── views/
│ ├── base_view.xml
│ └── todo_task_views.xml
│── security/
│ └── ir.model.access.csv
│── init.py
│── manifest.py

---

## ⚡ Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Abdelhameed97/custom_addons.git
   ```
