from django.contrib import admin
from .models import UserProfile, Property, PropertyImage, PropertyDocument, Review


admin.site.register(UserProfile)
admin.site.register(Property)
admin.site.register(PropertyImage)
admin.site.register(PropertyDocument)
admin.site.register(Review)