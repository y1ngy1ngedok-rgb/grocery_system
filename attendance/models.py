from django.conf import settings
from django.db import models
from django.utils import timezone


class Attendance(models.Model):
    employee = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='attendance_records')
    check_in = models.DateTimeField(default=timezone.now)
    check_out = models.DateTimeField(null=True, blank=True)
    notes = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ['-check_in']

    def __str__(self):
        return f'{self.employee} - {self.check_in:%Y-%m-%d}'

    @property
    def hours_worked(self):
        if not self.check_out:
            return None
        delta = self.check_out - self.check_in
        return round(delta.total_seconds() / 3600, 2)

    @property
    def is_open(self):
        return self.check_out is None
