from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .models.agent import Agent
from .models.admin import Admin
from .models.stations import Station
from .models.roles import Roles
from .models.genders import Genders
from .models.event import Event
from .models.patient import Patient
from .models.instrument import Instrument
from .models.event_case import EventCase
from .serializers import (AgentSerializer, AdminSerializer, StationSerializer, RolesSerializer, GendersSerializer
, EventSerializer, PatientSerializer, InstrumentSerializer, EventCaseSerializer)


class AgentViewSet(viewsets.ModelViewSet):
    # permission_classes = [IsAuthenticated]
    queryset = Agent.objects.all()
    serializer_class = AgentSerializer

    @action(detail=True, methods=['post'])
    def deactivate(self, request, pk=None):
        agent = self.get_object()
        agent.is_active = False
        agent.save()
        return Response({'status': 'Agent deactivated'}, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'])
    def activate(self, request, pk=None):
        agent = self.get_object()
        agent.is_active = True
        agent.save()
        return Response({'status': 'Agent activated'}, status=status.HTTP_200_OK)

    @action(detail=False, methods=['get'], url_path='autocomplete')
    def autocomplete(self, request):
        query = request.GET.get('q', None)
        if query:
            agents = Agent.objects.filter(name__icontains=query)
            serializer = AgentSerializer(agents, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response({"error": "No query parameter provided"}, status=status.HTTP_400_BAD_REQUEST)

class AdminViewSet(viewsets.ModelViewSet):
    # permission_classes = [IsAuthenticated]
    queryset = Admin.objects.all()
    serializer_class = AdminSerializer


class StationViewSet(viewsets.ModelViewSet):
    # permission_classes = [IsAuthenticated]
    queryset = Station.objects.all()
    serializer_class = StationSerializer


class RolesViewSet(viewsets.ModelViewSet):
    # permission_classes = [IsAuthenticated]
    queryset = Roles.objects.all()
    serializer_class = RolesSerializer


class GendersViewSet(viewsets.ModelViewSet):
    # permission_classes = [IsAuthenticated]
    queryset = Genders.objects.all()
    serializer_class = GendersSerializer


class EventViewSet(viewsets.ModelViewSet):
    # permission_classes = [IsAuthenticated]
    queryset = Event.objects.all()
    serializer_class = EventSerializer

    @action(detail=True, methods=['post'])
    def delete(self, request, pk=None):
        event = self.get_object()
        event.is_deleted = True
        event.save()
        return Response({'status': 'Event deleted'}, status=status.HTTP_200_OK)


class PatientViewSet(viewsets.ModelViewSet):
    # permission_classes = [IsAuthenticated]
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer

    @action(detail=True, methods=['post'])
    def deactivate(self, request, pk=None):
        patient = self.get_object()
        patient.is_active = False
        patient.save()
        return Response({'status': 'Patient deactivated'}, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'])
    def activate(self, request, pk=None):
        patient = self.get_object()
        patient.is_active = True
        patient.save()
        return Response({'status': 'Patient activated'}, status=status.HTTP_200_OK)

    @action(detail=False, methods=['get'], url_path='autocomplete')
    def autocomplete(self, request):
        query = request.GET.get('q', None)
        if query:
            patients = Patient.objects.filter(name__icontains=query)
            serializer = PatientSerializer(patients, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response({"error": "No query parameter provided"}, status=status.HTTP_400_BAD_REQUEST)


class InstrumentViewSet(viewsets.ModelViewSet):
    # permission_classes = [IsAuthenticated]
    queryset = Instrument.objects.all()
    serializer_class = InstrumentSerializer

    @action(detail=True, methods=['post'])
    def delete(self, request, pk=None):
        instrument = self.get_object()
        instrument.is_deleted = True
        instrument.save()
        return Response({'status': 'Instrument deleted'}, status=status.HTTP_200_OK)

    @action(detail=False, methods=['get'], url_path='autocomplete')
    def autocomplete(self, request):
        query = request.GET.get('q', None)
        if query:
            instruments = Instrument.objects.filter(name__icontains=query)
            serializer = InstrumentSerializer(instruments, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response({"error": "No query parameter provided"}, status=status.HTTP_400_BAD_REQUEST)

class EventCaseViewSet(viewsets.ModelViewSet):
    queryset = EventCase.objects.all()
    serializer_class = EventCaseSerializer

    def create(self, request, *args, **kwargs):
        if isinstance(request.data, list):
            # Bulk create
            unique_data = []
            existing_data = []

            for item in request.data:
                if not EventCase.objects.filter(event=item['event'], case=item['case']).exists():
                    unique_data.append(item)
                else:
                    existing_data.append(item)

            if unique_data:
                serializer = self.get_serializer(data=unique_data, many=True)
                serializer.is_valid(raise_exception=True)
                self.perform_create(serializer)
                headers = self.get_success_headers(serializer.data)
                response_data = {
                    "created": serializer.data,
                    "duplicates": existing_data
                }
                return Response(response_data, status=status.HTTP_201_CREATED, headers=headers)
            else:
                return Response({"error": "All provided items are duplicates"}, status=status.HTTP_400_BAD_REQUEST)

        else:
            # Single create
            if EventCase.objects.filter(event=request.data['event'], case=request.data['case']).exists():
                return Response({"error": "Duplicate event-case pair"}, status=status.HTTP_400_BAD_REQUEST)

            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            self.perform_create(serializer)
            headers = self.get_success_headers(serializer.data)
            return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    def perform_create(self, serializer):
        serializer.save()