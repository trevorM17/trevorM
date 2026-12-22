from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create Administrator and Employee role groups"

    def handle(self, *args, **options):
        for name in ("Administrator", "Employee"):
            Group.objects.get_or_create(name=name)
        self.stdout.write(self.style.SUCCESS("Roles ready: Administrator, Employee"))
