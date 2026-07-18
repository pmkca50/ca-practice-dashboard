from django.contrib import admin
from .models import Client, DirectorPartner, ComplianceTask

class DirectorInline(admin.TabularInline):
    model = DirectorPartner
    extra = 1  # Shows one empty row by default

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('client_name', 'entity_type', 'pan', 'gst_due_date')
    list_filter = ('entity_type',)
    search_fields = ('client_name', 'pan')
    inlines = [DirectorInline] # This allows adding directors inside the client page

admin.site.register(ComplianceTask)