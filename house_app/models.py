from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField
from django.conf import settings


class UserProfile(AbstractUser):
    user_name = models.CharField(max_length=30)
    phone_number = PhoneNumberField(null=True, blank=True)
    RoleChoices = (
    ('admin', 'admin'), #75%
    ('seller', 'seller'), #50%
    ('beyer', 'beyer'),) #25%
    role = models.CharField(max_length=30, choices=RoleChoices)
    date_registered = models.DateTimeField(auto_now_add=True)



class Property(models.Model):
    title_ru = models.CharField(max_length=255)
    title_en = models.CharField(max_length=255, blank=True, null=True)
    description_ru = models.TextField()
    description_en = models.TextField(blank=True, null=True)
    PROPERTY_TYPE_CHOICES = (
        ('apartment', 'Apartment'),
        ('house', 'House'),
        ('land', 'Land'),
        ('commercial', 'Commercial'),)
    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPE_CHOICES)
    region = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    district = models.CharField(max_length=100, blank=True, null=True)
    address = models.CharField(max_length=255)
    area = models.FloatField(help_text="Площадь в м²")
    price = models.DecimalField(max_digits=12, decimal_places=2)
    rooms = models.PositiveIntegerField()
    floor = models.PositiveIntegerField()
    total_floors = models.PositiveIntegerField()
    CONDITION_CHOICES = (
        ('new', 'new'),
        ('good', 'good'),
        ('needs_repair', 'needs_repair'),)
    condition = models.CharField(max_length=20,choices=CONDITION_CHOICES)
    seller = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title_ru



class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='properties/images/')

    def __str__(self):
        return f"Image for {self.property.id}"


class PropertyDocument(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE)
    document = models.FileField(upload_to='properties/documents/')
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name




class Review(models.Model):
    author = models.ForeignKey(UserProfile,on_delete=models.CASCADE, related_name='reviews_written')
    seller = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='reviews_received')
    rating = models.PositiveSmallIntegerField(choices=((i, i) for i in range(1, 6)))
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('author', 'seller')
        ordering = ['-created_at']

    def __str__(self):
        return f"Review {self.rating}/5 from {self.author} to {self.seller}"
