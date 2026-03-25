# BlogSpace - Django Blog Application

A full-featured blog application built with Django. This project was developed as a university-level web development assignment. It features a clean, responsive UI built with Bootstrap 5 and includes all standard functionalities of a modern blog platform.

## Features

* **User Authentication:** Registration, login, and logout flows.
* **Profiles:** Custom user profiles with avatars (profile pictures) and bios.
* **Blog Posts:** 
  * Create, Read, Update, and Delete (CRUD) functionality.
  * Only authors can edit or delete their own posts.
  * Image upload support for post thumbnails.
* **Categories:** Organize and filter posts by categories (e.g., Technology, Lifestyle).
* **Search:** Search for posts by title or content.
* **Responsive Design:** Mobile-friendly UI using Bootstrap 5.

## Prerequisites

Before you begin, ensure you have met the following requirements:
* Python 3.8 or higher installed on your machine.
* `pip` (Python package installer).

## Installation & Running Locally

Follow these steps to get your development environment running:

**1. Clone the repository:**
```bash
git clone <your-repository-url>
cd DjangoBlogApp
```

**2. Create and activate a virtual environment (Recommended):**
*   **Windows:**
    ```bash
    python -m venv venv
    venv\Scripts\activate
    ```
*   **macOS and Linux:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

**3. Install dependencies:**
```bash
pip install -r requirements.txt
```

**4. Navigate to the Django project directory:**
```bash
cd django_app
```

**5. Apply database migrations:**
This command will create the local SQLite database (`db.sqlite3`) and set up the tables.
```bash
python manage.py migrate
```

**6. Create an admin account (Optional but recommended):**
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin user so you can access the Django admin panel (`/admin/`) to add categories.

**7. Run the development server:**
```bash
python manage.py runserver
```

**8. Access the application:**
Open your web browser and navigate to:
`http://127.0.0.1:8000/`

---
*Developed with Python & Django.*
