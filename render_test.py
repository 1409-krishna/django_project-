import os
import django
from django.template import TemplateSyntaxError
from django.template.loader import render_to_string

os.environ.setdefault('DJANGO_SETTINGS_MODULE','JOB.settings')
django.setup()

templates = [
    'index.html', 'about.html', 'contact.html', 'category.html',
    'joblist.html', 'jobdetail.html', 'testimonial.html', '404.html'
]

for t in templates:
    print('\n' + '='*60)
    print('Rendering', t)
    try:
        out = render_to_string(t, {})
        print(out[:800])
        print('\n(OK)')
    except TemplateSyntaxError as e:
        print('TEMPLATE SYNTAX ERROR in', t, ':', e)
    except Exception as e:
        print('ERROR rendering', t, ':', type(e).__name__, e)
