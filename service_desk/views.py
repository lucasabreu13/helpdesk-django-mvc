from django.db.models import Count, Q
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, TemplateView, UpdateView

from .forms import TicketForm
from .models import Asset, Ticket


class DashboardView(TemplateView):
    template_name = "service_desk/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["open_count"] = Ticket.objects.filter(status__in=[Ticket.Status.OPEN, Ticket.Status.IN_PROGRESS]).count()
        context["high_priority_count"] = Ticket.objects.filter(priority=Ticket.Priority.HIGH).exclude(status=Ticket.Status.RESOLVED).count()
        context["resolved_count"] = Ticket.objects.filter(status=Ticket.Status.RESOLVED).count()
        context["offline_assets"] = Asset.objects.filter(status=Asset.Status.OFFLINE).count()
        context["by_department"] = (
            Ticket.objects.values("department__name")
            .annotate(total=Count("id"), open_total=Count("id", filter=Q(status__in=[Ticket.Status.OPEN, Ticket.Status.IN_PROGRESS])))
            .order_by("department__name")
        )
        context["recent_tickets"] = Ticket.objects.select_related("department", "asset")[:6]
        return context


class TicketListView(ListView):
    model = Ticket
    template_name = "service_desk/ticket_list.html"
    context_object_name = "tickets"
    paginate_by = 10

    def get_queryset(self):
        queryset = Ticket.objects.select_related("department", "asset")
        status = self.request.GET.get("status")
        if status:
            queryset = queryset.filter(status=status)
        return queryset


class TicketCreateView(CreateView):
    model = Ticket
    form_class = TicketForm
    template_name = "service_desk/ticket_form.html"
    success_url = reverse_lazy("ticket-list")


class TicketUpdateView(UpdateView):
    model = Ticket
    form_class = TicketForm
    template_name = "service_desk/ticket_form.html"
    success_url = reverse_lazy("ticket-list")


class AssetListView(ListView):
    model = Asset
    template_name = "service_desk/asset_list.html"
    context_object_name = "assets"

    def get_queryset(self):
        return Asset.objects.select_related("department")

# Create your views here.
