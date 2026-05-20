from django.urls import path

from .views import AssetListView, DashboardView, TicketCreateView, TicketListView, TicketUpdateView

urlpatterns = [
    path("", DashboardView.as_view(), name="dashboard"),
    path("tickets/", TicketListView.as_view(), name="ticket-list"),
    path("tickets/new/", TicketCreateView.as_view(), name="ticket-create"),
    path("tickets/<int:pk>/edit/", TicketUpdateView.as_view(), name="ticket-update"),
    path("assets/", AssetListView.as_view(), name="asset-list"),
]
