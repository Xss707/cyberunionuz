from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import uuid


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=20, blank=True)
    telegram_username = models.CharField(max_length=50, blank=True)
    bio = models.TextField(blank=True)

    registration_ip = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.TextField(blank=True)
    device_info = models.CharField(max_length=255, blank=True)

    registration_date = models.DateTimeField(default=timezone.now)
    last_login_date = models.DateTimeField(auto_now=True)

    unique_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)

    def __str__(self):
        return self.user.username

    class Meta:
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'


class Course(models.Model):
    COURSE_TYPES = [
        ('basic', 'Basic'),
        ('premium', 'Premium'),
        ('team', 'Team'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    course_type = models.CharField(max_length=10, choices=COURSE_TYPES)
    duration = models.CharField(max_length=100)
    features = models.TextField(help_text="Enter features separated by commas")
    is_popular = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title

    def get_features_list(self):
        return self.features.split(',')


class CourseEnrollment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrollment_date = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    payment_status = models.BooleanField(default=False)
    contact_info = models.TextField(blank=True)

    class Meta:
        unique_together = ['user', 'course']

    def __str__(self):
        return f"{self.user.username} - {self.course.title}"
