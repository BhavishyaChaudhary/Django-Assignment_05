<<<<<<< HEAD
# University Exam Form Portal

A simple Django application for managing university exam form submissions.

## Features

- **Authentication System**: Login and logout using Django's built-in authentication
- **Dashboard**: Welcome message and navigation to exam form after login
- **Exam Form**: Submit exam registration with fields for:
  - Full Name
  - Course
  - Year (1st-4th year)
  - Address
  - Phone Number
- **Success Page**: Confirmation after successful form submission
- **Admin Panel**: Manage submitted forms and view user submissions

## Project Structure

```
examportal/
├── manage.py
├── examportal/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── forms/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── migrations/
├── templates/
│   ├── login.html
│   ├── dashboard.html
│   ├── exam_form.html
│   └── success.html
└── db.sqlite3
```

## Installation & Setup

1. **Clone or navigate to the project directory**:
   ```
   cd assignment full stack
   ```

2. **Install Django** (if not already installed):
   ```
   pip install django
   ```

3. **Run migrations** (already done, but if needed):
   ```
   python manage.py migrate
   ```

4. **Create test users** (already done):
   ```
   python manage.py create_users
   ```

5. **Start the development server**:
   ```
   python manage.py runserver
   ```

6. **Access the application**:
   - Application: http://127.0.0.1:8000
   - Admin Panel: http://127.0.0.1:8000/admin

## Test Credentials

### Student Accounts:
- **Username**: student1 | **Password**: pass123
- **Username**: student2 | **Password**: pass123

### Admin Account:
- **Username**: admin | **Password**: admin123

## Usage

1. **Login**: Visit http://127.0.0.1:8000 and login with student credentials
2. **Dashboard**: After login, you'll see a welcome message and "Fill Exam Form" button
3. **Submit Form**: Click "Fill Exam Form" to fill out and submit the exam registration
4. **Success**: After submission, you'll see a success page
5. **Logout**: Click logout to return to the login page

## API Endpoints

- `/login/` - Login page
- `/logout/` - Logout
- `/dashboard/` - User dashboard
- `/exam-form/` - Exam form page
- `/success/` - Success page after submission
- `/admin/` - Django admin panel

## Model

### ExamForm
- **user**: Foreign Key to User (tracks which student submitted the form)
- **full_name**: Student's full name
- **course**: Course name
- **year**: Academic year (1-4)
- **address**: Student's address
- **phone**: Contact phone number
- **submitted_at**: Timestamp of submission

## Views (Function-Based)

1. **login_view**: Handles user authentication
2. **logout_view**: Logs out the user
3. **dashboard**: Shows welcome message and form link
4. **exam_form_page**: Displays and processes the exam form
5. **success_page**: Confirmation page after submission

## Security Features

- CSRF protection on all forms
- Login required decorators on protected views
- Password stored securely using Django's authentication system
- Admin panel protected by authentication

## Customization

### Styling
- All templates use inline CSS with a modern gradient design
- Colors: Purple gradient (#667eea to #764ba2)
- Easily customizable by modifying the `<style>` tags in templates

### Database
- SQLite3 (default, suitable for development)
- Can be switched to PostgreSQL or MySQL by updating settings.py

## Notes

- Forms use `function-based views` for simplicity
- All templates use Django template language with CSRF tokens
- The application uses Django's built-in User model
- No external frontend frameworks required (pure HTML/CSS)

## Troubleshooting

**Issue**: "No such table" error
- **Solution**: Run `python manage.py migrate`

**Issue**: Users not created
- **Solution**: Run `python manage.py create_users`

**Issue**: Static files not loading
- **Solution**: Run `python manage.py collectstatic`

**Issue**: Module not found errors
- **Solution**: Ensure you're in the correct directory and have Django installed

## Future Enhancements

- Email notifications on form submission
- Form validation and error messages
- User profile page
- Form history/previous submissions
- PDF export of submitted forms
- Email verification for registration
=======
# Django-Assignment_05
>>>>>>> 6318d98029e4658f2346cfe90f5b4a32a9082e11
