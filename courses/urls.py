from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('author/', views.author_page, name='author'),
    path('services/', views.services_page, name='services'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('enroll/<int:course_id>/', views.enroll_course, name='enroll_course'),
    path('dashboard/', views.user_dashboard, name='dashboard'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
]