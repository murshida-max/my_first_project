from django.contrib import admin
from .models import Book,Author,Cart,CartItem

# Register your models here.
admin.site.register(Book)
admin.site.register(Author)
admin.site.register(Cart)
