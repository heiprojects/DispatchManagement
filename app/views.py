from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .models.chief_complaint import ChiefComplaint
from .models.agent import Agent
from .models.admin import Admin
from .models.stations import Station
from .models.roles import Roles
from .models.genders import Genders
from .models.event import Event
from .models.patient import Patient
from .serializers import (AgentSerializer, AdminSerializer, StationSerializer, RolesSerializer, GendersSerializer
, EventSerializer, PatientSerializer, ChiefComplaintSerializer)

from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from django.contrib.auth import authenticate
from .serializers import AdminLoginSerializer


@api_view(['POST'])
@permission_classes([AllowAny])
def admin_login(request):
    username = request.data.get('username')
    password = request.data.get('password')

    try:
        admin = Admin.objects.get(username=username, password=password)
        refresh = RefreshToken.for_user(admin)
        return Response({
            'refresh': str(refresh),
            'access': str(refresh.access_token),
            'user_id': admin.id,
            'username': admin.username
        }, status=status.HTTP_200_OK)
    except Admin.DoesNotExist:
        return Response({'error': 'Invalid credentials'},
                        status=status.HTTP_401_UNAUTHORIZED)

class AgentViewSet(viewsets.ModelViewSet):
    # permission_classes = [IsAuthenticated]
    queryset = Agent.objects.filter(is_active=True)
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
            agents = Agent.objects.filter(name__icontains=query, is_active=True)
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
    queryset = Event.objects.filter(is_deleted=False)
    serializer_class = EventSerializer

    @action(detail=True, methods=['post'])
    def delete(self, request, pk=None):
        event = self.get_object()
        event.is_deleted = True
        event.save()
        return Response({'status': 'Event deleted'}, status=status.HTTP_200_OK)


class PatientViewSet(viewsets.ModelViewSet):
    # permission_classes = [IsAuthenticated]
    queryset = Patient.objects.filter(is_active=True)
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
            patients = Patient.objects.filter(name__icontains=query, is_active=True)
            serializer = PatientSerializer(patients, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response({"error": "No query parameter provided"}, status=status.HTTP_400_BAD_REQUEST)

class ChiefComplaintViewSet(viewsets.ModelViewSet):
    queryset = ChiefComplaint.objects.all()
    serializer_class = ChiefComplaintSerializer

    @action(detail=False, methods=['get'], url_path='autocomplete')
    def autocomplete(self, request):
        query = request.GET.get('q', None)
        if query:
            chief_complaints = ChiefComplaint.objects.filter(type__icontains=query)
            serializer = ChiefComplaintSerializer(chief_complaints, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response({"error": "No query parameter provided"}, status=status.HTTP_400_BAD_REQUEST)