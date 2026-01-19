from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Project, TimeEntry

from django.http import JsonResponse
from django.contrib.admin.views.decorators import staff_member_required

@login_required
def dashboard(request):
    # 1. Check if the user is ALREADY working on a job
    # We look for an entry where 'end_time' is None (still running)
    active_entry = TimeEntry.objects.filter(user=request.user, end_time__isnull=True).first()
    
    # 2. If they aren't working, show them the list of active projects
    available_projects = Project.objects.filter(is_active=True)
    
    context = {
        'active_entry': active_entry,
        'projects': available_projects
    }
    return render(request, 'timesheets/dashboard.html', context)

@login_required
def clock_in(request, project_id):
    # 1. Prevent double clock-ins
    if TimeEntry.objects.filter(user=request.user, end_time__isnull=True).exists():
        return redirect('dashboard')
        
    project = get_object_or_404(Project, id=project_id)
    
    # 2. Create the new time entry
    TimeEntry.objects.create(
        user=request.user,
        project=project
    )
    
    return redirect('dashboard')

@login_required
def clock_out(request, entry_id):
    entry = get_object_or_404(TimeEntry, id=entry_id, user=request.user)
    
    if request.method == 'POST':
        # 1. Capture the Custom Data
        # We look at the Project's schema to know what questions to ask
        schema = entry.project.custom_fields_schema
        answers = {}
        
        for field in schema:
            field_id = field.get('id')
            # We grab the data from the HTML form using the ID
            answers[field_id] = request.POST.get(f"custom_{field_id}")
            
        # 2. Save everything
        entry.end_time = timezone.now()
        entry.custom_data = answers
        entry.save()
        
        return redirect('dashboard')
        
    return render(request, 'timesheets/clock_out.html', {'entry': entry})


@staff_member_required
def export_timesheets(request):
    # 1. Get all completed entries that haven't been synced yet
    # (For this demo, we'll just grab all completed ones)
    entries = TimeEntry.objects.filter(end_time__isnull=False)
    
    export_data = []
    
    for entry in entries:
        # Calculate duration in hours
        duration = entry.end_time - entry.start_time
        hours = duration.total_seconds() / 3600
        
        # Build the payload for the "Accounting Software"
        item = {
            "employee_id": entry.user.username,
            "project_code": entry.project.job_code,
            "date": entry.start_time.strftime("%Y-%m-%d"),
            "hours": round(hours, 2),
            "custom_data": entry.custom_data  # Sending the copper/hazards info
        }
        export_data.append(item)
    
    # In a real app, you would do: requests.post('https://quickbooks...', json=export_data)
    # For the capstone, we return the JSON to the browser to PROVE it works.
    return JsonResponse({"status": "success", "payload": export_data}, json_dumps_params={'indent': 2})