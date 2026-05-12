# FastAPI Custom Template

A customizable backend starter template built with FastAPI for quickly creating scalable and modular API applications.

---

# Overview

This project provides a custom template system for generating backend applications with commonly used modules and configurations.

The template helps developers quickly bootstrap a production-ready FastAPI project with optional features such as:

* JWT Authentication
* Encryption utilities
* Database setup
* Modular API structure
* Environment configuration
* Custom middleware support

---

# Features

* Interactive project creation
* Modular architecture
* Configurable authentication system
* Optional encryption support
* Environment variable integration
* Ready-to-use backend structure
* CLI-based application generator

---

# Requirements

Before using the template, install the required Python packages.

Example:

```bash
pip install fastapi uvicorn
```

You may also need additional dependencies depending on the modules selected during project creation.

---

# Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd fastapi-template
```

Install the package locally:

```bash
pip install .
```

or:

```bash
python setup.py install
```

---

# Usage

After installation, run the custom command:

```bash
create-fastapi-app
```

The CLI will ask a few configuration questions, such as:

* Do you want JWT authentication?
* Do you want encryption utilities?
* Database integration required?
* Additional module preferences

Based on your selections, the generator automatically creates the appropriate backend structure and modules.

---

# Generated Project Structure

Example generated structure:

```text
project_name/
│
├── app/
│   ├── routes/
│   ├── models/
│   ├── middleware/
│   ├── auth/
│   ├── utils/
│   └── config/
│
├── .env
├── requirements.txt
├── main.py
└── README.md
```

---

# Technologies Used

* Python
* FastAPI
* asyncio
* JWT
* dotenv


---

# Notes

* Ensure Python is installed before running the generator.
* Some modules may require additional third-party packages.
* It is recommended to use a virtual environment for development.

---
