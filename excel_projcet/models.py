from django.db import models

class ExcelFile(models.Model):
    STATUS_CHOICES = (
        ('draft', 'Draft'),
        ('published', 'Published'),
    )

    file = models.FileField(upload_to='excels/')
    uploaded_by = models.CharField(max_length=100)
    uploaded_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')

    def __str__(self):
        return self.file.name
