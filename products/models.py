# scanner_project/products/models.py

from django.db import models

class Product(models.Model):
    barcode_id = models.CharField(max_length=20, unique=True, primary_key=True)
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='product_images/', blank=True, null=True)
    quantity = models.IntegerField(default=0)

    def _str_(self):
        return self.name