Asset Management System

Project Overview

The **Asset Management System** is a RESTful backend application developed using **FastAPI**. It enables organizations to manage company assets, allocate them to employees, and track asset usage through secure authentication and role-based authorization.

This project implements JWT authentication, asset management, asset allocation, reporting, search, filtering, pagination, and business rule validations.


Features

Authentication

* JWT Authentication
* User Registration
* User Login
* Password Hashing using bcrypt
* Role-Based Authorization

Roles

* **Admin**

  * Manage assets
  * Manage allocations
  * View reports

* **Employee**

  * Login securely
  * View only assigned assets



Asset Management

* Create Asset
* View All Assets
* View Asset by ID
* Update Asset
* Soft Delete Asset
* Unique Asset Tag Validation

Asset Allocation

* Allocate assets to employees
* Return allocated assets
* Mark assets as lost
* Prevent duplicate active allocations
* Allow reassignment after return


Reports

* View assets assigned to an employee
* Search assets by asset name
* Search assets by asset tag
* Filter assets by status
* Pagination support

Business Rules

* One employee can have multiple assets.
* One asset can be assigned to only one employee at a time.
* Returned assets can be reassigned.
* Duplicate active allocations are prevented.
* Asset tags must be unique.
* Soft delete is implemented for assets.
* Employees can view only their assigned assets.

Tech Stack

* Python 3
* FastAPI
* SQLAlchemy
* SQLite
* Pydantic
* JWT Authentication
* Passlib (bcrypt)
* Uvicorn
* Pytest

Project Structure

text
asset_management_system/
│
├── app/
│   ├── auth.py
│   ├── assets.py
│   ├── allocations.py
│   ├── reports.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── dependencies.py
│   ├── security.py
│   └── __init__.py
│
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_assets.py
│   ├── test_allocations.py
│   └── test_reports.py
│
├── main.py
├── requirements.txt
├── README.md
└── assets.db


Installation

Clone Repository

bash
git clone <repository-url>
cd asset_management_system

Create Virtual Environment

bash
python -m venv venv

Activate Virtual Environment

**Windows**

bash
venv\Scripts\activate


Install Dependencies

bash
pip install -r requirements.txt


Run the Application

bash
uvicorn main:app --reload


API Documentation:
http://127.0.0.1:8000/docs




Authentication APIs

| Method | Endpoint         | Description   |
| ------ | ---------------- | ------------- |
| POST   | `/auth/register` | Register User |
| POST   | `/auth/login`    | Login User    |



Asset APIs

| Method | Endpoint             |
| ------ | -------------------- |
| POST   | `/assets/`           |
| GET    | `/assets/`           |
| GET    | `/assets/{asset_id}` |
| PUT    | `/assets/{asset_id}` |
| DELETE | `/assets/{asset_id}` |


Allocation APIs

| Method | Endpoint                       |
| ------ | ------------------------------ |
| POST   | `/allocations/`                |
| GET    | `/allocations/`                |
| GET    | `/allocations/{allocation_id}` |
| PUT    | `/allocations/{allocation_id}` |



Report APIs

| Method | Endpoint                          |
| ------ | --------------------------------- |
| GET    | `/reports/employee/{employee_id}` |
| GET    | `/reports/search`                 |
| GET    | `/reports/status`                 |
| GET    | `/reports/assets`                 |


Testing

Run all test cases:

bash
python -m pytest

Example output:

text
=========================
5 passed
=========================


Future Improvements

* Refresh Token Authentication
* Email Notifications
* Asset Maintenance Tracking
* Asset Categories
* Audit Logs
* Dashboard Analytics
* PostgreSQL Support
* Docker Deployment



Author

Tharun

