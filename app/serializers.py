# serializers.py
from rest_framework import serializers
from django.contrib.auth import authenticate
from .models.agent import Agent
from .models.admin import Admin
from .models.stations import Station
from .models.roles import Roles
from .models.genders import Genders
from .models.event import Event
from .models.patient import Patient
from .models.chief_complaint import ChiefComplaint


class AgentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Agent
        fields = '__all__'

class AdminLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_staff:
            return {'user': user, 'token': user.auth_token.key}
        raise serializers.ValidationError("Invalid credentials")

class AdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = Admin
        fields = '__all__'


class StationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Station
        fields = '__all__'


class RolesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Roles
        fields = '__all__'


class GendersSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genders
        fields = '__all__'


class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = '__all__'


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = '__all__'

class ChiefComplaintSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChiefComplaint
        fields = '__all__'