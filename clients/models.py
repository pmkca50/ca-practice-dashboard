from django.db import models
from django.contrib.auth.models import User

class Client(models.Model):
    ENTITY_CHOICES = [
        ('PROPRIETOR', 'Proprietorship'),
        ('PARTNERSHIP', 'Partnership Firm'),
        ('COMPANY', 'Private Limited Company'),
        ('LLP', 'Limited Liability Partnership'),
    ]

    # Links this client to a specific CA/Firm
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='my_clients', null=True)

    # Common Fields
    entity_type = models.CharField(max_length=20, choices=ENTITY_CHOICES)
    client_name = models.CharField(max_length=255)
    pan = models.CharField(max_length=10, unique=True)
    mobile = models.CharField(max_length=15)
    nature_of_business = models.TextField()
    onedrive_link = models.URLField(max_length=500, blank=True)

    # Specific for Proprietors
    aadhar_no = models.CharField(max_length=12, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    # Specific for Firms/Companies/LLPs
    registration_no = models.CharField(max_length=50, blank=True, null=True)
    incorporation_date = models.DateField(blank=True, null=True)
    
    # KYC Checklist (Yes/No fields)
    has_pan_card = models.BooleanField(default=False)
    has_aadhar_card = models.BooleanField(default=False)
    has_coi_moa_aoa = models.BooleanField(default=False)
    has_partnership_deed = models.BooleanField(default=False)
    has_msme_cert = models.BooleanField(default=False)
    
    # Compliance Tracking
    gst_due_date = models.IntegerField(default=20)

    def __str__(self):
        return f"{self.client_name} ({self.pan})"

class DirectorPartner(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='directors')
    name = models.CharField(max_length=255)
    pan = models.CharField(max_length=10)
    din_dpin = models.CharField(max_length=8, blank=True, null=True)
    aadhar = models.CharField(max_length=12, blank=True, null=True)
    kyc_document_link = models.URLField(max_length=500, blank=True)

    def __str__(self):
        return f"{self.name} ({self.client.client_name})"

class ComplianceTask(models.Model):
    TASK_TYPES = [
        ('GST', 'GST Filing'),
        ('ITR', 'Income Tax Return'),
        ('MCA', 'MCA Filing'),
        ('AUDIT', 'Tax Audit'),
    ]
    ENTITY_TARGET = [
        ('ALL', 'All Entities'),
        ('COMPANY', 'Companies Only'),
        ('LLP', 'LLPs Only'),
        ('PROP', 'Proprietors Only'),
    ]

    task_name = models.CharField(max_length=100)
    task_type = models.CharField(max_length=10, choices=TASK_TYPES)
    applicable_to = models.CharField(max_length=10, choices=ENTITY_TARGET)
    due_date = models.DateField()

    def __str__(self):
        return f"{self.task_name} - {self.due_date}"