from django.urls import path
from . import views

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    InterventionTypeViewSet, MessageButtonViewSet, MessageTypeViewSet,
    MessageCodeViewSet, MessageCodeRolesViewSet, MessageButtonFlowViewSet,
    WhatsAppTextMessageViewSet, WhatsAppReplyListMessageViewSet,
    WhatsAppReplyListMessageButtonsViewSet, WhatsAppButtonsMessageViewSet,
    WhatsAppButtonsMessageButtonsViewSet, WhatsAppAudioMessageViewSet,
    WhatsAppTemplateMessageViewSet, WhatsAppLocationRequestMessageViewSet,
    WhatsAppLocationMessageViewSet, WhatsAppLinkMessageViewSet, LanguageViewSet
)

router = DefaultRouter()
router.register(r'intervention-types', InterventionTypeViewSet)
router.register(r'message-buttons', MessageButtonViewSet)
router.register(r'message-types', MessageTypeViewSet)
router.register(r'message-codes', MessageCodeViewSet)
router.register(r'message-code-roles', MessageCodeRolesViewSet)
router.register(r'message-button-flows', MessageButtonFlowViewSet)
router.register(r'whatsapp-text-messages', WhatsAppTextMessageViewSet)
router.register(r'whatsapp-reply-list-messages', WhatsAppReplyListMessageViewSet)
router.register(r'whatsapp-reply-list-message-buttons', WhatsAppReplyListMessageButtonsViewSet)
router.register(r'whatsapp-buttons-messages', WhatsAppButtonsMessageViewSet)
router.register(r'whatsapp-buttons-message-buttons', WhatsAppButtonsMessageButtonsViewSet)
router.register(r'whatsapp-audio-messages', WhatsAppAudioMessageViewSet)
router.register(r'whatsapp-template-messages', WhatsAppTemplateMessageViewSet)
router.register(r'whatsapp-location-request-messages', WhatsAppLocationRequestMessageViewSet)
router.register(r'whatsapp-location-messages', WhatsAppLocationMessageViewSet)
router.register(r'whatsapp-link-messages', WhatsAppLinkMessageViewSet)
router.register(r'languages', LanguageViewSet)

urlpatterns = [
    # path('/api/', include(router.urls), name="api"),
    path("", views.index, name="whatsapp"),
]