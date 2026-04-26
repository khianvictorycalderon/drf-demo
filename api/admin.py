from django.contrib import admin
from .models import Book

# Register your models here.
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "published_year")
    search_fields = ("title")
    list_filter = ("published_year")
    ordering = ("title")

admin.site.site_header = "Book Management System"
admin.site.site_title = "Book Admin Portal"
admin.site.index_title = "Welcome to Book Dashboard"

admin.site.register(Book)