from django.db import models

class Product(models.Model):

    name = models.CharField(max_length=255)
    composition = models.TextField()
    box_size = models.CharField(max_length=50)
    mrp = models.DecimalField(max_digits=10, decimal_places=2)
    image_url = models.URLField(blank=True, null=True)
    category = models.CharField(max_length=50)
    type = models.CharField(max_length=50, default='General')

    class Meta:
        db_table = "product"

    def __str__(self):
        return self.name
