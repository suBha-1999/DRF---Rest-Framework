from django.db import models

# Create your models here.
class TeaTypes(models.Model):
    Tea_id = models.CharField(max_length = 10)
    Tea_name = models.CharField(max_length=20)
    Tea_area = models.CharField(max_length = 20)

    def __str__(self):
        return self.Tea_name