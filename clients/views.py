import urllib.parse
from django.shortcuts import render
from .models import Client, ComplianceTask
from datetime import date
from django.contrib.auth.decorators import login_required

@login_required # This forces a login to see the dashboard
def dashboard(request):
    today = date.today()
    # Filter only for the logged-in user
    clients = Client.objects.filter(created_by=request.user)
    # ... rest of the logic stays the same ...

def dashboard(request):
    today = date.today()
    clients = Client.objects.all()
    tasks = ComplianceTask.objects.all()
    alerts = []

    for task in tasks:
        # Filter logic to match task with specific client types
        relevant_clients = clients
        if task.applicable_to == 'COMPANY':
            relevant_clients = clients.filter(entity_type='COMPANY')
        elif task.applicable_to == 'LLP':
            relevant_clients = clients.filter(entity_type='LLP')
        elif task.applicable_to == 'PROP':
            relevant_clients = clients.filter(entity_type='PROPRIETOR')

        for client in relevant_clients:
            days_left = (task.due_date - today).days
            
            # Create alert if due in 15 days or less
            if days_left <= 15:
                # Prepare WhatsApp link
                msg = f"Reminder from CA Office: Dear {client.client_name}, your {task.task_name} is due on {task.due_date}. Please submit docs."
                whatsapp_url = f"https://wa.me/91{client.mobile}?text={urllib.parse.quote(msg)}"

                alerts.append({
                    'client_name': client.client_name,
                    'task': task.task_name,
                    'due_date': task.due_date,
                    'days_left': days_left,
                    'whatsapp': whatsapp_url,
                })

    return render(request, 'clients/dashboard.html', {'alerts': alerts, 'clients': clients})