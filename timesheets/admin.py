from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Project, TimeEntry

# 1. Register the Custom User
admin.site.register(User, UserAdmin)

# 2. Register the Project
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):  # <--- Fixed this line
    list_display = ('name', 'job_code', 'is_active')
    search_fields = ('name', 'job_code')

# 3. Register the Time Entry
@admin.register(TimeEntry)
class TimeEntryAdmin(admin.ModelAdmin): # <--- Fixed this line
    list_display = ('user', 'project', 'start_time', 'end_time', 'duration_display')
    list_filter = ('project', 'user')
    
    def duration_display(self, obj):
        if obj.end_time:
            return obj.end_time - obj.start_time
        return "In Progress"
    duration_display.short_description = "Duration"