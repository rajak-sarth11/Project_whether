from django.contrib import admin
from .models import Question  # 1. Pehle apne model ko yahan bulao (import)

# 2. Ab Django ko batao ki ye model Admin panel mein dikhna chahiye
admin.site.register(Question)