from django.contrib import admin
from .models import User_login_info
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin
from .models import Category, Dish 

admin.site.unregister(User)

admin.site.register(Category)
admin.site.register(Dish)

@admin.register(User)
class NewAdmin(UserAdmin):
    readonly_fields = ['date_joined']

    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        
        if not request.user.is_superuser:
            form.base_fields['username'].disabled = True
            
        return form



@admin.register(User_login_info)
class User_login_info_Admin(admin.ModelAdmin):
    list_display = ('username', 'email')
    
    search_fields = ('username',)










