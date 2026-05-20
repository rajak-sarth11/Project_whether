from django.contrib import admin
from magic.models import Student # 1. Pehle apne model ko yahan bulao (import)
from .models import info
# 2. Ab Django ko batao ki ye model Admin panel mein dikhna chahiye
admin.site.register(Student)
admin.site.register(info)

