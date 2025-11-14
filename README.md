# Mental Health Self-Assessment Platform

A Django-based web application that allows users to self-assess their mental health status and receive personalized guidance and recommendations for support.

## Features

- **Comprehensive Assessment**: 25 questions across 5 categories:
  - Anxiety
  - Depression
  - Stress
  - Self-Esteem
  - Social Support

- **Personalized Results**: 
  - Overall score calculation
  - Category-wise breakdown
  - Severity assessment (Low, Moderate, High, Severe)
  - Visual representation with progress bars

- **Comprehensive Guidance System**:
  - Personalized guidance based on assessment results
  - Category-specific recommendations
  - Actionable next steps
  - **Support Resources Page**: Dedicated page with categorized mental health resources
  - **Personalized Resource Recommendations**: Resources shown based on your assessment results
  - Crisis helplines prominently displayed
  - Professional help directories
  - Mobile apps and online resources
  - Support groups and educational materials

- **User-Friendly Interface**:
  - Modern, responsive design
  - Gradient backgrounds and smooth animations
  - Mobile-friendly layout
  - Intuitive navigation

- **Privacy-Focused**:
  - Anonymous assessments using session IDs
  - No personal information required
  - Secure data handling

## Installation

1. **Prerequisites**:
   - Python 3.8 or higher
   - Django 5.2.4 or compatible version

2. **Setup**:
   ```bash
   # Install dependencies (if using requirements.txt)
   pip install django
   
   # Run migrations
   python manage.py migrate
   
   # Load initial questions
   python manage.py load_questions
   
   # Load initial support resources
   python manage.py load_support_resources
   
   # Create superuser (optional, for admin access)
   python manage.py createsuperuser
   ```

3. **Run the Development Server**:
   ```bash
   python manage.py runserver
   ```

4. **Access the Application**:
   - Home page: `http://127.0.0.1:8000/`
   - Admin panel: `http://127.0.0.1:8000/admin/`

## Usage

1. **Taking an Assessment**:
   - Visit the home page to learn about the assessment
   - Click "Begin Assessment" to start
   - Answer all 25 questions using the 1-5 scale:
     - 1 = Never/Rarely
     - 2 = Occasionally
     - 3 = Sometimes
     - 4 = Often
     - 5 = Always/Very Often
   - Submit your responses

2. **Viewing Results**:
   - After submission, you'll be redirected to your results page
   - Review your overall score and category breakdowns
   - Read your personalized guidance and recommendations
   - Save or share your session ID if you want to reference results later

3. **Support Resources**:
   - Visit the "Support Resources" page from the navigation menu
   - Filter resources by category (anxiety, depression, stress, etc.)
   - Access crisis helplines, professional help directories, apps, and more
   - Resources are also automatically shown on your results page based on your assessment

4. **Managing Questions and Resources (Admin)**:
   - Log into the admin panel with your superuser account
   - Navigate to "Questions" to add, edit, or delete questions
   - Navigate to "Support Resources" to manage mental health resources
   - Questions and resources are organized by category and priority

## Project Structure

```
Django/
├── assessment/              # Main app
│   ├── models.py           # Question, AssessmentResponse, AssessmentResult
│   ├── views.py            # Assessment views and logic
│   ├── urls.py             # App URL configuration
│   ├── admin.py            # Admin interface configuration
│   ├── templates/          # HTML templates
│   └── management/         # Custom management commands
│       └── commands/
│           └── load_questions.py
├── mental_health/          # Project settings
│   ├── settings.py         # Django settings
│   ├── urls.py             # Root URL configuration
│   └── wsgi.py
├── manage.py
└── README.md
```

## Important Disclaimers

⚠️ **This application is for informational purposes only.**

- This assessment is **not a diagnostic tool** and does not replace professional mental health evaluation
- Results are based on self-reported responses and provide general insights only
- If you're experiencing a mental health emergency, please:
  - Contact emergency services (911 in the US)
  - Call the National Suicide Prevention Lifeline: **988**
  - Text the Crisis Text Line: **HOME to 741741**
  - Seek immediate professional help

## Customization

### Adding New Questions

You can add questions through:
1. **Admin Panel**: Log in and add questions directly
2. **Management Command**: Modify `assessment/management/commands/load_questions.py` and run it again

### Modifying Guidance Logic

Edit the `generate_guidance()` function in `assessment/views.py` to customize the guidance and recommendations based on your needs.

### Styling

Templates include inline CSS. To use external stylesheets:
1. Create a `static/` directory
2. Add your CSS files
3. Update templates to use `{% load static %}` and link to your CSS files

## Development

### Running Tests
```bash
python manage.py test
```

### Database Management
```bash
# Create migrations after model changes
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Access Django shell
python manage.py shell
```

## License

This project is provided as-is for educational and informational purposes.

## Support

For questions or issues, please refer to:
- Django Documentation: https://docs.djangoproject.com/
- Mental Health Resources: See recommendations in assessment results

---

**Remember**: Taking care of your mental health is important. If you need help, don't hesitate to reach out to professionals or support services.

