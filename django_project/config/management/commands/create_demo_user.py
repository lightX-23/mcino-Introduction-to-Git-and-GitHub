from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create or reset the course demo login account"

    def handle(self, *args, **options):
        User = get_user_model()
        username = "student"
        password = "DemoPass123!"
        user, created = User.objects.get_or_create(username=username)
        user.set_password(password)
        user.is_active = True
        user.save()
        action = "Created" if created else "Updated"
        self.stdout.write(self.style.SUCCESS(
            f"{action} demo user '{username}'. You can now test POST /login/."
        ))
