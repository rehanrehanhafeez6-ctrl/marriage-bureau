import random
from datetime import date, timedelta
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from profiles.models import Profile


class Command(BaseCommand):
    help = 'Test ke liye nakli profiles banata hai'

    def handle(self, *args, **options):
        cities = ['Multan', 'Lahore', 'Karachi', 'Islamabad', 'Bahawalpur']
        education = ['Matric', 'Intermediate', 'BS', 'MS']
        for i in range(1, 21):
            user, created = User.objects.get_or_create(username='user' + str(i))
            if created:
                user.set_password('test12345')
                user.save()
            Profile.objects.get_or_create(user=user, defaults={
                'full_name': 'Test User ' + str(i),
                'gender': 'M' if i % 2 else 'F',
                'date_of_birth': date.today() - timedelta(days=365 * random.randint(20, 35)),
                'city': random.choice(cities),
                'education': random.choice(education),
                'profession': 'Job',
                'is_approved': True,
            })
        self.stdout.write('20 test profiles ban gaye')