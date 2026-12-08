import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ftsproject.settings')
django.setup()

from django.core.management import call_command

call_command('loaddata', 'fts_data.json')