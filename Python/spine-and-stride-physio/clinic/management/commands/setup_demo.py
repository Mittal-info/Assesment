import os
from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.contrib.auth import get_user_model
from clinic.models import TreatmentType, Service

class Command(BaseCommand):
    help = "Create the six starter services, Staff group and staff_demo account."

    def handle(self, *args, **options):
        types = [
            (1, "Pain relief", "Relief from neck, back and shoulder pain.", "Rs. 450 per session", 10),
            (2, "Sports rehab", "Rehabilitation for sports-related injuries.", "Rs. 600 per session; 10% off for 6+ sessions", 12),
            (3, "Post-surgery", "Rehabilitation after surgery or fracture.", "Rs. 900 first session, then Rs. 500 each", 8),
        ]
        for no, name, desc, rate, maximum in types:
            TreatmentType.objects.update_or_create(type_no=no, defaults={
                "name": name, "description": desc, "rate_description": rate, "max_sessions": maximum
            })
        services = [
            (101, "Neck & Back Relief", 1),
            (102, "Shoulder Relief", 1),
            (103, "Cricket Injury Rehab", 2),
            (104, "Runner's Knee Rehab", 2),
            (105, "Knee Replacement Rehab", 3),
            (106, "Fracture Rehab", 3),
        ]
        for code, name, type_no in services:
            Service.objects.update_or_create(code=code, defaults={
                "name": name, "treatment_type": TreatmentType.objects.get(type_no=type_no)
            })

        group, _ = Group.objects.get_or_create(name="Staff")
        content_type = ContentType.objects.get_for_model(Service)
        permissions = Permission.objects.filter(
            content_type=content_type,
            codename__in=["add_service", "change_service", "delete_service"]
        )
        group.permissions.set(permissions)

        password = os.environ.get("STAFF_DEMO_PASSWORD")
        if not password:
            raise CommandError("Set STAFF_DEMO_PASSWORD in your .env before running setup_demo.")
        User = get_user_model()
        user, created = User.objects.get_or_create(username="staff_demo", defaults={"email": "staff_demo@example.com"})
        user.is_staff = True
        user.set_password(password)
        user.save()
        user.groups.add(group)
        self.stdout.write(self.style.SUCCESS("Starter data, Staff group and staff_demo account are ready."))
