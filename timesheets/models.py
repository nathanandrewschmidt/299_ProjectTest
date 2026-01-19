from django.db import models
from django.contrib.auth.models import AbstractUser

# 1. The Custom User Model
# We extend the default user so we can add specific fields like 'role'.
class User(AbstractUser):
    IS_MANAGER = 'Manager'
    IS_ELECTRICIAN = 'Electrician'
    
    ROLE_CHOICES = [
        (IS_MANAGER, 'Project Manager'),
        (IS_ELECTRICIAN, 'Electrician'),
    ]
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=IS_ELECTRICIAN)

    def __str__(self):
        return f"{self.username} ({self.role})"

# 2. The Project/Job Site
class Project(models.Model):
    name = models.CharField(max_length=100)
    job_code = models.CharField(max_length=20, unique=True, help_text="Unique code for accounting sync")
    is_active = models.BooleanField(default=True)
    
    # This is the "Magic Field" for customization.
    # Managers will save a list here like: 
    # [{"id": "weather", "label": "Weather?", "type": "text"}, {"id": "copper", "label": "Copper Used?", "type": "number"}]
    custom_fields_schema = models.JSONField(default=list, blank=True, help_text="Define extra questions for this job here.")

    def __str__(self):
        return f"{self.name} [{self.job_code}]"

# 3. The Time Card
class TimeEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='timesheets')
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    
    start_time = models.DateTimeField(auto_now_add=True)
    end_time = models.DateTimeField(null=True, blank=True)
    
    # This stores the ANSWERS to the custom questions.
    # Example: {"weather": "Rainy", "copper": "50ft"}
    custom_data = models.JSONField(default=dict, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.project.name} ({self.start_time.date()})"