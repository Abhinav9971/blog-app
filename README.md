# Blog Application

This is a full-featured Blog Application built using the Django web framework. The application allows users to create, read, update, and delete blog posts, as well as manage user authentication and comments.

## Features

- **Post Management**: Full CRUD functionality for blog posts with support for rich content including formatted text, images, and links.
- **User Authentication**: Secure registration, login, and logout functionality. Users can manage their profiles.
- **Comments System**: Logged-in users can comment on posts, and manage their own comments.
- **Responsive Design**: A clean and intuitive UI that works well on both desktop and mobile devices.
- **Error Handling**: User-friendly error messages and form validation.

## Project Structure

```
blog-app/
├── blog/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── blog_app/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── manage.py
└── README.md
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd blog-app
   ```

2. Create a virtual environment and activate it:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

4. Apply migrations:
   ```
   python manage.py migrate
   ```

5. Create a superuser (optional):
   ```
   python manage.py createsuperuser
   ```

6. Run the development server:
   ```
   python manage.py runserver
   ```

## Usage

- Access the application at `http://127.0.0.1:8000/`.
- Use the navigation bar to explore the home page, create posts, and manage your profile.
- Logged-in users can comment on posts and manage their comments.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.