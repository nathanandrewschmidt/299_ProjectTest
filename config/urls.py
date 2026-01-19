from django.contrib import admin
from django.urls import path, include  # <--- Make sure 'include' is imported

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('', include('timesheets.urls')),  # <--- Add this line!
    # This sends the homepage traffic ('') to your timesheets app.
]