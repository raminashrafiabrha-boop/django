from django.conf import settings
from django.urls import path
from django.http import HttpResponse
from django.core.wsgi import get_wsgi_application

if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY='django-insecure-hello-world',
        INSTALLED_APPS=[
            'django.contrib.contenttypes',
            'django.contrib.auth',
        ],
        DATABASES={
            'default': {
                'ENGINE': 'django.db.backends.sqlite3',
                'NAME': ':memory:',
            }
        }
    )

def hello_world(request):
    return HttpResponse('''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Hello World - Django</title>
        <style>
            body { font-family: Arial, sans-serif; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; background: linear-gradient(135deg, #00b4db 0%, #0083b0 100%); }
            .container { text-align: center; color: white; }
            h1 { font-size: 3em; margin: 0; }
            p { font-size: 1.2em; margin-top: 10px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Hello World!</h1>
            <p>Welcome to Django</p>
        </div>
    </body>
    </html>
    ''')

urlpatterns = [
    path('', hello_world),
]

if __name__ == '__main__':
    from django.core.management import execute_from_command_line
    execute_from_command_line(['manage.py', 'runserver'])
