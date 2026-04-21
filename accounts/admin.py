from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import Profile, Product

# 1. Профильді User ішінде көру (Inline)
class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False

class UserAdmin(BaseUserAdmin):
    inlines = (ProfileInline,)

# Ескі User тіркеуін өшіріп, жаңасын тіркеу
admin.site.unregister(User)
admin.site.register(User, UserAdmin)

# 2. Тауарларды тіркеу
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price')
    list_filter = ('category',)
    search_fields = ('name',)


from django.contrib import admin
from .models import Profile

admin.site.register(Profile)