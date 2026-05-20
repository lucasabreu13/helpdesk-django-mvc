from django.core.management.base import BaseCommand
from django.utils import timezone

from service_desk.models import Asset, Department, Ticket


class Command(BaseCommand):
    help = "Cria dados de exemplo para desenvolvimento local."

    def handle(self, *args, **options):
        ti, _ = Department.objects.get_or_create(name="Tecnologia", defaults={"manager": "Lucas"})
        ecommerce, _ = Department.objects.get_or_create(name="E-commerce", defaults={"manager": "Operacao"})
        financeiro, _ = Department.objects.get_or_create(name="Financeiro", defaults={"manager": "Backoffice"})

        notebook, _ = Asset.objects.get_or_create(
            tag="NB-1024",
            defaults={
                "name": "Notebook atendimento",
                "department": ecommerce,
                "status": Asset.Status.ACTIVE,
                "last_seen_at": timezone.now(),
            },
        )
        firewall, _ = Asset.objects.get_or_create(
            tag="FW-EDGE-01",
            defaults={
                "name": "Firewall matriz",
                "department": ti,
                "status": Asset.Status.ACTIVE,
                "last_seen_at": timezone.now(),
            },
        )
        erp_terminal, _ = Asset.objects.get_or_create(
            tag="ERP-TERM-07",
            defaults={
                "name": "Terminal ERP",
                "department": financeiro,
                "status": Asset.Status.OFFLINE,
            },
        )

        Ticket.objects.get_or_create(
            title="Falha ao emitir nota no ERP",
            defaults={
                "requester": "Carolina",
                "department": financeiro,
                "asset": erp_terminal,
                "priority": Ticket.Priority.HIGH,
                "status": Ticket.Status.OPEN,
                "description": "Terminal do financeiro nao conclui emissao de nota.",
            },
        )
        Ticket.objects.get_or_create(
            title="Revisar regra de frete no e-commerce",
            defaults={
                "requester": "Rafael",
                "department": ecommerce,
                "asset": notebook,
                "priority": Ticket.Priority.MEDIUM,
                "status": Ticket.Status.IN_PROGRESS,
                "description": "Frete gratis precisa considerar faixa de CEP.",
            },
        )
        Ticket.objects.get_or_create(
            title="Validar backup do firewall",
            defaults={
                "requester": "Infra",
                "department": ti,
                "asset": firewall,
                "priority": Ticket.Priority.LOW,
                "status": Ticket.Status.RESOLVED,
                "description": "Backup de configuracao validado apos alteracao de regra.",
                "resolved_at": timezone.now(),
            },
        )

        self.stdout.write(self.style.SUCCESS("Dados de exemplo criados."))
