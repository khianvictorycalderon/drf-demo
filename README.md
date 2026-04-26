# Django REST Framework Demo
Uses a built in REST APIs path with router without manually having to code each views individually.

# API Endpoints

- GET    ` /api/books/` → list all books  
- POST   `/api/books/` → create a book  
- GET    `/api/books/{id}/` → retrieve a single book  
- PUT    `/api/books/{id}/` → update a book (full update)  
- PATCH  `/api/books/{id}/` → update a book (partial update)  
- DELETE `/api/books/{id}/` → delete a book  

## Setup
1. Clone this repository by running `git clone https://github.com/khianvictorycalderon/drf-demo.git`
2. Generate a safe key using this command in your python interpreter or cmd:
    ```python
    from django.core.management.utils import get_random_secret_key
    print(get_random_secret_key())
    ```
3. Create an `.env` file that contains (paste the generated key in `DJANGO_SECRET_KEY`):
    ```env
    DJANGO_ENV=development
    DJANGO_SECRET_KEY=your-key-here
    DEBUG=True
    ALLOWED_HOSTS=127.0.0.1, localhost
    CORS_ALLOWED_ORIGINS=http://localhost:7000, https://apixer.vercel.app
    ```
    Change the allowed credentials depending on where you want your project to be tested.
4. Run the following command for database migration:
    - `python manage.py makemigrations` or `py manage.py makemigrations`
    - `python manage.py migrate` or `py manage.py migrate`
5. To run the server, run `py manage.py runserver` or `python manage.py runserver`
    ```bash
    py manage.py runserver 7000
    python manage.py runserver 7000
    ```
    Change the `7000` if the port is used already or don't have permission for that port.
6. To create another app, just run `python manage.py startapp <app-name>` or `py manage.py startapp <app-name>`, example: `py manage.py startapp myapp`

## Admin Access
- Create a superuser first by running `py/python manage.py createsuperuser`.
- You will be asked to provide credentials information, fill it out.
- Then go to `/admin` of where django is hosted and login there.

## Prerequisites:
Install the following first (globally) if you haven't installed it yet:
- `pip install django django-cors-headers djangorestframework`