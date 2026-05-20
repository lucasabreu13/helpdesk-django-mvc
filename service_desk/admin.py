from django.contrib import admin

from .models import Asset, Department, Ticket


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name", "manager")
    search_fields = ("name", "manager")


@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ("tag", "name", "department", "status", "last_seen_at")
    list_filter = ("status", "department")
    search_fields = ("tag", "name")


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("title", "requester", "department", "priority", "status", "created_at")
    list_filter = ("priority", "status", "department")
    search_fields = ("title", "requester", "description")

# Register your models here.
