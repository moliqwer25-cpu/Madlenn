from django.contrib import admin
from django.urls import path
from accounts import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_view, name='index'),       # Ең бірінші ашылатын бет
    path('home/', views.home_page, name='home'),     # Басты бет
    path('logout/', views.logout_view, name='logout'), # Шығу
    path('about/', views.about_page, name='about'),
    path('catalog/', views.catalog_page, name='catalog'),
    path('orders/', views.orders_page, name='orders'),
    path('contacts/', views.contacts_page, name='contacts'),
    path('profile/', views.profile_page, name='profile'),
    path('api/register/', views.register_view),
    path('api/update-profile/', views.update_profile, name='update_profile'),
    path('api/chat/', views.chat_api, name='chat_api'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)