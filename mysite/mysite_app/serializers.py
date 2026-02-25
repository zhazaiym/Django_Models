from rest_framework import serializers
from .models import House,  Diabetes, Avocado, Bank, Titanic, Mushroom, Telecom, StudentPerformance

class HousePredictSerializer(serializers.ModelSerializer):
    class Meta:
        model = House
        fields = '__all__'


class DiabetesPredictSerializer(serializers.ModelSerializer):
    class Meta:
        model = Diabetes
        fields = '__all__'


class AvocadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Avocado
        fields = '__all__'


class BankPredictSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bank
        fields = '__all__'


class TitanicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Titanic
        fields = '__all__'


class MushroomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mushroom
        fields = '__all__'


class TelecomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Telecom
        fields = '__all__'

class StudentPerformanceSerializers(serializers.ModelSerializer):
    class Meta:
        model = StudentPerformance
        fields = '__all__'