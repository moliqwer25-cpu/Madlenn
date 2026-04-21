from django.shortcuts import render, redirect
from django.contrib.auth import logout, authenticate, login
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
from django.http import JsonResponse
from .models import Profile, Product
import json

# 1. Авторизация беті
def index_page(request):
    if request.user.is_authenticated:
        return redirect('home')
    return render(request, 'index.html')

# 2. Басты бет
@login_required(login_url='/')
def home_page(request):
    return render(request, 'home.html')

@login_required(login_url='/')
def about_page(request):
    return render(request, 'about.html')

@login_required(login_url='/')
def orders_page(request):
    return render(request, 'orders.html')

@login_required(login_url='/')
def contacts_page(request):
    return render(request, 'contacts.html')

# 3. Шығу
def logout_view(request):
    logout(request)
    return redirect('index')

# 4. Профиль беті - МӘЛІМЕТТЕРДІҢ АУЫСПАУЫ ҮШІН ТҮЗЕТІЛДІ
@login_required(login_url='/')
def profile_page(request):
    # request.user арқылы тек қазіргі кіріп тұрған адамның профилін аламыз
    profile = getattr(request.user, 'profile', None)
    return render(request, 'profile.html', {
        'user': request.user, # Пайдаланушы мәліметтері
        'profile': profile    # Профиль мәліметтері (телефон, аватар)
    })

# 5. Тіркелу API - БАЗАҒА САҚТАУ ЖӘНЕ АВТО-КИРУ ТҮЗЕТІЛДІ
@csrf_exempt
def register_view(request):
    if request.method == 'POST':
        try:
            # Мәліметтерді POST-тан аламыз
            u = request.POST.get('username')
            p = request.POST.get('password')
            email = request.POST.get('email')
            f_name = request.POST.get('first_name')
            l_name = request.POST.get('last_name')
            phone = request.POST.get('phone')

            if User.objects.filter(username=u).exists():
                return JsonResponse({'status': 'error', 'message': 'Бұл логин бос емес'}, status=400)

            # 1. Пайдаланушыны жасау және САҚТАУ
            user = User.objects.create_user(username=u, password=p, email=email)
            user.first_name = f_name if f_name else ""
            user.last_name = l_name if l_name else ""
            user.save() # Бұл өте маңызды!

            # 2. Профильді жасау
            avatar = request.FILES.get('avatar')
            Profile.objects.create(user=user, phone=phone, avatar=avatar)

            # 3. Автоматты түрде жүйеге кіргізу
            login(request, user)

            return JsonResponse({'status': 'success'})
        except Exception as e:
            print(f"Registration error: {e}")
            return JsonResponse({'status': 'error', 'message': str(e)}, status=500)

# 6. Кіру API
@csrf_exempt
def login_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            username = data.get('username')
            password = data.get('password')
            
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                return JsonResponse({'status': 'success', 'message': 'Кіру сәтті!'}, status=200)
            else:
                return JsonResponse({'status': 'error', 'message': 'Логин немесе пароль қате!'}, status=400)
        except Exception:
            return JsonResponse({'status': 'error', 'message': 'Деректер форматы қате'}, status=400)
            
    return render(request, 'index.html')

# 7. Профильді жаңарту
@login_required
@csrf_exempt
def update_profile(request):
    if request.method == 'POST':
        try:
            user = request.user
            profile = user.profile
            
            user.first_name = request.POST.get('first_name')
            user.last_name = request.POST.get('last_name')
            user.email = request.POST.get('email')
            
            profile.phone = request.POST.get('phone')
            
            if 'avatar' in request.FILES:
                profile.avatar = request.FILES['avatar']
            
            user.save()
            profile.save()
            
            return JsonResponse({'status': 'success'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Invalid request'}, status=400)

# 8. Каталог
def catalog_page(request):
    all_products = Product.objects.all()
    return render(request, 'catalog.html', {'products': all_products})

# 9. Чат бот API
@csrf_exempt
def chat_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_text = data.get('message', '').lower()

            responses = {
                "сәлем": "Сәлеметсіз бе! MADLEN кондитерлік үйіне қош келдіңіз. Сізге қалай көмектесе аламын?",
                "баға": "Біздің торттардың бағасы 6000 ₸-ден басталады. Толық мәліметті 'Каталог' бөлімінен көре аласыз.",
                "жеткізу": "Алматы қаласы бойынша жеткізу 09:00-ден 22:00-ге дейін жұмыс істейді. Біздің дүкенде тапсырыстарға жеткізу тегін!",
                "торт": "Бізде Медовик, Наполеон, Қызыл барқыт және тағы басқа 20-дан астам торт түрі бар.",
                "десерт": "Бізде Макарон, Чизкейк, Тирамису секілді десерттердің 10-нан астам түрлері бар.",
                "байланыс": "Бізбен +7 777 123 45 67 нөмірі немесе әлеуметтік желілер арқылы хабарласуға болады.",
                "мекен-жай": "Біздің мекен жайымыз Алматы қаласы, Абая көшесі 150.",
                "рахмет": "Оқасы жоқ! Біз сізге әрқашан қуаныштымыз!"
            }

            reply = "Кешіріңіз, мен сізді түсінбедім. 'Баға', 'Жеткізу' немесе 'Торттар' туралы сұрап көріңізші."
            
            for key, response_text in responses.items():
                if key in user_text:
                    reply = response_text
                    break

            return JsonResponse({'reply': reply})
        except Exception:
            return JsonResponse({'reply': "Техникалық ақау шықты."}, status=500)
    return JsonResponse({'error': 'Invalid request'}, status=400)