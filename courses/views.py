from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.http import JsonResponse
from .models import Course, CourseEnrollment, UserProfile
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_POST
from django.db import IntegrityError
import user_agents

def index(request):
    # Если пользователь не авторизован, перенаправляем на регистрацию
    if not request.user.is_authenticated:
        return redirect('register')
    
    courses = [
        {
            'title': 'Android Ethical Hacking & Pentest',
            'price': '299,000',
            'duration': 'Video + materiallar',
            'features': ['12 ta modul (video)', 'PDF checklist & cheat‑sheet', 'Hayotiy misollar'],
            'is_popular': False
        },
        {
            'title': 'Osint',
            'price': '249,000',
            'duration': 'Mentorlik + yopiq chat',
            'features': ['Hammasi + 4 ta live sessiya', 'Homework\'lar + feedback', 'Telegram yopiq guruh'],
            'is_popular': True
        },
        {
            'title': 'Team',
            'price': 'Kontakt',
            'duration': '3+ kishi uchun',
            'features': ['Guruh chegirmasi', 'HR/Manager bilan aloqa', 'Sertifikat + Q&A'],
            'is_popular': False
        },
        {
            'title': 'IP Kamera Pentest: Hujum usullari va himoya choralarini o‘rganish',
            'price': '199,000',
            'duration': 'Mentorlik + yopiq chat',
            'features': ['Hammasi + 4 ta live sessiya', 'Homework\'lar + feedback', 'Telegram yopiq guruh'],
            'is_popular': True
        },
        {
            'title': 'Ijtimoiy muhandislik va Etik Xakerlik (Ijtimoiy tarmoqlar misolida)',
            'price': '299,000',
            'duration': 'Mentorlik + yopiq chat',
            'features': ['Hammasi + 4 ta live sessiya', 'Homework\'lar + feedback', 'Telegram yopiq guruh'],
            'is_popular': True
        },
        {
            'title': 'Malware Analysis & Defense',
            'price': '399,000',
            'duration': 'Video + materiallar',
            'features': ['12 ta modul (video)', 'PDF checklist & cheat‑sheet', 'Hayotiy misollar'],
            'is_popular': False
        }
    ]
    return render(request, 'courses/index.html', {'courses': courses})

# Добавляем недостающие функции
def author_page(request):
    if not request.user.is_authenticated:
        return redirect('register')
    return render(request, 'courses/author.html')

def services_page(request):
    if not request.user.is_authenticated:
        return redirect('register')
    return render(request, 'courses/services.html')

@csrf_protect
def register_view(request):
    # Если пользователь уже авторизован, перенаправляем на главную
    if request.user.is_authenticated:
        return redirect('index')
    
    is_login_mode = False
    
    if request.method == 'POST':
        if 'login' in request.POST:
            # Обработка входа
            is_login_mode = True
            form = AuthenticationForm(request, data=request.POST)
            if form.is_valid():
                username = form.cleaned_data.get('username')
                password = form.cleaned_data.get('password')
                user = authenticate(username=username, password=password)
                if user is not None:
                    login(request, user)
                    messages.success(request, f"Xush kelibsiz, {username}!")
                    return redirect('index')
            messages.error(request, "Login yoki parol noto'g'ri.")
        else:
            # Обработка регистрации
            form = UserCreationForm(request.POST)
            if form.is_valid():
                try:
                    user = form.save()
                    
                    # Получаем информацию о пользователе
                    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
                    ip = x_forwarded_for.split(',')[0] if x_forwarded_for else request.META.get('REMOTE_ADDR')
                    user_agent_string = request.META.get('HTTP_USER_AGENT', '')
                    
                    # Создаем профиль пользователя
                    UserProfile.objects.create(
                        user=user,
                        registration_ip=ip,
                        user_agent=user_agent_string
                    )
                    
                    login(request, user)
                    messages.success(request, "Muvaffaqiyatli ro'yxatdan o'tdingiz!")
                    return redirect('index')
                except IntegrityError:
                    form.add_error('username', 'Bu foydalanuvchi nomi band!')
    
    # GET запрос или ошибка формы
    login_form = AuthenticationForm()
    register_form = UserCreationForm()
    
    return render(request, 'courses/auth/register.html', {
        'login_form': login_form,
        'register_form': register_form,
        'is_login_mode': is_login_mode
    })

@csrf_protect
def login_view(request):
    if request.user.is_authenticated:
        return redirect('index')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Xush kelibsiz, {username}!")
                return redirect('index')
        messages.error(request, "Login yoki parol noto'g'ri.")
        return render(request, 'courses/auth/login.html', {'form': form})
    
    form = AuthenticationForm()
    return render(request, 'courses/auth/login.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    messages.info(request, "Siz tizimdan chiqdingiz.")
    return redirect('register')

@login_required
@require_POST
@csrf_protect
def enroll_course(request, course_id):
    try:
        course = Course.objects.get(id=course_id)
        enrollment, created = CourseEnrollment.objects.get_or_create(
            user=request.user,
            course=course,
            defaults={'status': 'pending'}
        )
        
        if created:
            return JsonResponse({
                'success': True,
                'message': 'Kursga yozildingiz! Tez orada siz bilan bog\'lanamiz.'
            })
        else:
            return JsonResponse({
                'success': False,
                'message': 'Siz allaqachon bu kursga yozilgansiz.'
            })
            
    except Course.DoesNotExist:
        return JsonResponse({
            'success': False,
            'message': 'Kurs topilmadi.'
        })

@login_required
def user_dashboard(request):
    enrollments = CourseEnrollment.objects.filter(user=request.user)
    return render(request, 'courses/dashboard.html', {'enrollments': enrollments})

@login_required
def admin_dashboard(request):
    if not request.user.is_superuser:
        return redirect('index')
    
    from django.contrib.auth.models import User
    from django.utils import timezone
    from datetime import timedelta
    
    total_users = User.objects.count()
    today_users = User.objects.filter(date_joined__date=timezone.now().date()).count()
    week_users = User.objects.filter(date_joined__date__gte=timezone.now().date() - timedelta(days=7)).count()
    total_courses = Course.objects.count()
    total_enrollments = CourseEnrollment.objects.count()
    
    # Get recent users
    recent_users = User.objects.order_by('-date_joined')[:10]
    
    context = {
        'total_users': total_users,
        'today_users': today_users,
        'week_users': week_users,
        'total_courses': total_courses,
        'total_enrollments': total_enrollments,
        'recent_users': recent_users,
    }
    
    return render(request, 'courses/admin_dashboard.html', context)