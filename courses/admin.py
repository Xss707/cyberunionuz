from django.contrib import admin
from .models import Course, CourseEnrollment, UserProfile
from django.utils import timezone
from django.http import HttpResponse
import csv

# Убедимся, что модель не регистрируется дважды
if UserProfile in admin.site._registry:
    admin.site.unregister(UserProfile)

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'registration_ip', 'device_info', 'registration_date', 'last_login_date']
    list_filter = ['registration_date', 'last_login_date']
    search_fields = ['user__username', 'registration_ip', 'device_info']
    readonly_fields = ['registration_date', 'last_login_date', 'unique_id']
    
    actions = ['export_to_csv']
    
    def export_to_csv(self, request, queryset):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="users.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['Username', 'Email', 'Registration IP', 'Device', 'Registration Date', 'Last Login'])
        
        for profile in queryset:
            writer.writerow([
                profile.user.username,
                profile.user.email,
                profile.registration_ip or 'N/A',
                profile.device_info or 'N/A',
                profile.registration_date.strftime('%Y-%m-%d %H:%M'),
                profile.last_login_date.strftime('%Y-%m-%d %H:%M')
            ])
        
        return response
    
    export_to_csv.short_description = "Export selected users to CSV"

# Регистрируем остальные модели только если они еще не зарегистрированы
if Course not in admin.site._registry:
    @admin.register(Course)
    class CourseAdmin(admin.ModelAdmin):
        list_display = ['title', 'price', 'course_type', 'is_popular', 'created_at']
        list_filter = ['course_type', 'is_popular', 'created_at']
        search_fields = ['title', 'description']
        list_editable = ['price', 'is_popular']

if CourseEnrollment not in admin.site._registry:
    @admin.register(CourseEnrollment)
    class CourseEnrollmentAdmin(admin.ModelAdmin):
        list_display = ['user', 'course', 'enrollment_date', 'status', 'payment_status']
        list_filter = ['status', 'payment_status', 'enrollment_date']
        search_fields = ['user__username', 'course__title']
        list_editable = ['status', 'payment_status']