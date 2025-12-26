from django.db import models

# Create your models here.
class d123(models.Model):
    time123 = models.TextField(max_length=255)
    class Meta:
        db_table="d123"