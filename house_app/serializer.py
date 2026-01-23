from rest_framework import serializers
from .models import (
    UserProfile, Property, PropertyImage,PropertyDocument,Review,City,District
)


class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
       model = UserProfile
       fields = ['first_name', 'last_name', 'avatar','role' ]

       def get_queryset(self):
           return UserProfile.objects.filter(id=self.request.user.id)

class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
       model = UserProfile
       fields = '__all__'


    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)

class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = '__all__'


class PropertyListSerializer(serializers.ModelSerializer):
    property_image = PropertyImageSerializer()
    avg_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()
    get_price_property = serializers.SerializerMethodField()
    city = serializers.ModelSerializer(read_only=True)

    class Meta:
        model = Property
        fields = ['title','region','city',
                  'district','address','area','price','rooms','property_image',
                  'avg_rating','count_people','get_price_property']


        def get_avg_rating(self, obj):
            return obj.get_avg_rating()

        def get_count_people(self, obj):
            return obj.get_count_people()

        def get_price_property(self, obj):
            return obj.get_price_property()

class PropertyDetailSerializer(serializers.ModelSerializer):
    property_image = serializers.ModelSerializer()
    city = serializers.ModelSerializer(read_only=True)
    district = serializers.ModelSerializer(read_only=True)

    class Meta:
        model = Property
        fields = ['description','title','property_image',
                  'district','address','price','rooms','condition',
                  'created_at','updated_at','city']


class PropertyDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyDocument
        fields = '__all__'


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = '__all__'

class DistrictSerializer(serializers.ModelSerializer):
    class Meta:
        model = District
        fields = '__all__'