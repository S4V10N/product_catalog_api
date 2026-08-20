# Product Catalog API

A robust Backend API built with Python and Django REST Framework to manage a product catalog, including product CRUD operations, categories, and nested product variations.

## Tech Stack

- **Framework:** Django 6.0.5 (The main backend foundation)
- **API Toolkit:** Django REST Framework (The tool used to build the /api/ endpoints and serialization logic)
- **Testing:** Pytest & Pytest-Django (The test runner)
- **Database:** SQLite (The lightweight, local database)

---

## Getting Started

Follow these steps to set up and run the project locally on your machine.

### 1. Prerequisites

Ensure you have **Python 3.12 or higher** installed on your computer.

### 2. Installation & Setup

Clone the repository, navigate into the project folder, and set up your virtual environment:

# Clone the repository and open folder

```bash
git clone https://github.com/S4V10N/product_catalog_api.git
```

Navigate to the location of the folder and open vscode there

# Create a virtual environment

```bash
python -m venv venv
```

# Activate the virtual environment

On Windows:

```bash
.\venv\Scripts\activate
```

On Mac/Linux:

```bash
source venv/bin/activate
```

# Install required dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Database Mitigation

Before running the application, you need to create the local database tables. Run the following command in your terminal:

```bash
python manage.py migrate
```

---

## Running the Application

### 1. Start the Development Server

Launch the local API server with the following command:

```bash
python manage.py runserver
```

Once the server is running, the API will be available locally at: http://127.0.0.1:8000/

### 2. Core API Endpoints

You can test the following endpoints using a browser, Postman, or cURL:

Open Swagger UI: http://127.0.0.1:8000/api/docs/

API Root View: http://127.0.0.1:8000/api/

Product Catalog: http://127.0.0.1:8000/api/products/

Categories: http://127.0.0.1:8000/api/categories/

Product Variations: http://127.0.0.1:8000/api/products/variants/

### Running Tests

This project uses pytest to handle backend validation rules (such as verifying unique SKUs and non-negative pricing structures).

To execute the test suite, ensure your virtual environment is active and run:

```Bash
pytest
```
