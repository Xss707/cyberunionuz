from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta

def admin_stats(request):
    if request.path.startswith('/admin/'):
        total_users = User.objects.count()
        today_users = User.objects.filter(date_joined__date=timezone.now().date()).count()
        week_users = User.objects.filter(date_joined__date__gte=timezone.now().date() - timedelta(days=7)).count()
        
        return {
            'total_users': total_users,
            'today_users': today_users,
            'week_users': week_users,
        }
    return {}