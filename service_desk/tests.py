from django.test import TestCase
from django.urls import reverse

from .models import Asset, Department, Ticket


class TicketModelTests(TestCase):
    def test_mark_resolved_updates_status_and_timestamp(self):
        department = Department.objects.create(name="TI", manager="Lucas")
        ticket = Ticket.objects.create(
            title="Ajustar acesso",
            requester="Ana",
            department=department,
            priority=Ticket.Priority.HIGH,
            description="Usuario sem acesso ao ERP.",
        )

        ticket.mark_resolved()
        ticket.save()

        ticket.refresh_from_db()
        self.assertEqual(ticket.status, Ticket.Status.RESOLVED)
        self.assertIsNotNone(ticket.resolved_at)


class DashboardViewTests(TestCase):
    def test_dashboard_renders_counts(self):
        department = Department.objects.create(name="TI", manager="Lucas")
        asset = Asset.objects.create(tag="NB-1", name="Notebook", department=department)
        Ticket.objects.create(
            title="Trocar equipamento",
            requester="Ana",
            department=department,
            asset=asset,
            description="Equipamento com lentidao.",
        )

        response = self.client.get(reverse("dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Painel operacional")

# Create your tests here.
