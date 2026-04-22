from django.db import models
from django.utils import timezone
# Create your models here.

class Register(models.Model):
    rg_id = models.AutoField(primary_key=True, unique=True)
    rg_name = models.CharField(max_length=100)
    rg_mobile = models.CharField(max_length=100)
    rg_email = models.CharField(max_length=100)
    rg_password = models.CharField(max_length=100)
    rg_status = models.CharField(max_length=100, default="0")

class PredictHistory(models.Model):
    ph_id = models.AutoField(primary_key=True, unique=True)
    ph_image = models.CharField(max_length=100, default="")
    ph_result = models.TextField(max_length=100, default="")
    ph_status = models.CharField(max_length=100, default="0")
    ph_created_by = models.CharField(max_length=100, default="")