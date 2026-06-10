from django.db import models

# Create your models here.

class Account(models.Model):
    ACCOUNT_TYPES=[
        ('SAVINGS','Savings'),
        ('CURRENT','Current'),
    ]

    name=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    balance=models.DecimalField(max_digits=12,decimal_places=2,default=0)
    account_type=models.CharField(max_length=20,choices=ACCOUNT_TYPES)

    def __str__(self):
        return self.name
