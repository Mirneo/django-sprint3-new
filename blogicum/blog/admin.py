from django.contrib import admin

from .models import Category, Location, Post

admin.site.register(Category, verbose_name='Блог')
admin.site.register(Location, verbose_name='Блог')
admin.site.register(Post, verbose_name='Блог')
