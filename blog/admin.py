from django.contrib import admin

from .models import *
# Register your models here.
@admin.register(Home)
class HomeAdmin(admin.ModelAdmin):
    list_display = ('name', 'content', 'title')
    search_fields = ('name',)
    list_filter = ('name',)

@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    list_display = ('name', 'content', 'title')
    search_fields = ('name',)
    list_filter = ('name',)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    list_filter = ('name',)

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'subject', 'message')
    search_fields = ('name',)
    list_filter = ('name',)

@admin.register(Ishchi)
class IshchiAdmin(admin.ModelAdmin):
    list_display = ('name', 'content', 'start_year')
    search_fields = ('name',)
    list_filter = ('name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'title')
    search_fields = ('name',)
    list_filter = ('name',)


