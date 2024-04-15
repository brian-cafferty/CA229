from django.contrib import admin
from .models import TvTitle, TvInfo

# Register your models here.

admin.site.register(TvTitle)
admin.site.register(TvInfo)