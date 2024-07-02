# serializers.py
from rest_framework import serializers
from .models.agent import Agent
from .models.admin import Admin
from .models.stations import Station
from .models.roles import Roles
from .models.genders import Genders
from .models.event import Event
from .models.patient import Patient
from .models.instrument import Instrument
from .models.event_case import EventCase


class AgentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Agent
        fields = '__all__'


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


class InstrumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instrument
        fields = '__all__'


class EventCaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventCase
        fields = '__all__'
