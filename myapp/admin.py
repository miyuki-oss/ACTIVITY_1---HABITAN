from django.contrib import admin
from .models import Entry, Item

admin.site.register(Item)
admin.site.register(Entry)