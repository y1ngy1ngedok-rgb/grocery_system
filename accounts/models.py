from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user with a role that drives access control across the app."""

    class Role(models.TextChoices):
        ADMIN = 'ADMIN', 'Admin'
        EMPLOYEE = 'EMPLOYEE', 'Employee'

    role = models.CharField(max_length=10, choices=Role.choices, default=Role.EMPLOYEE)
    phone_number = models.CharField(max_length=20, blank=True)
    date_hired = models.DateField(null=True, blank=True)
    is_active_employee = models.BooleanField(
        default=True,
        help_text='Uncheck to disable this account without deleting it.',
    )

    @property
    def is_admin(self):
        return self.role == self.Role.ADMIN or self.is_superuser

    def __str__(self):
        return f'{self.get_full_name() or self.username} ({self.get_role_display()})'
