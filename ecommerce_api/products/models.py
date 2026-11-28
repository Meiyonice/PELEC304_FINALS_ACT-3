from django.db import models

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('Drawing', 'Drawing'),
        ('Coloring', 'Coloring'),
        ('Painting', 'Painting'),
        ('Brushes', 'Brushes'),
        ('Paper & Sketchbooks', 'Paper & Sketchbooks'),
        ('Writing', 'Writing'),
        ('Crafting', 'Crafting'),
        ('Accessories', 'Accessories'),
    ]

    id = models.AutoField(primary_key=True)
    sku = models.CharField(max_length=30, unique=True)
    name = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    product_line = models.CharField(max_length=100, blank=True)
    description = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    material = models.CharField(max_length=100, blank=True)
    color = models.CharField(max_length=100, blank=True)
    size = models.CharField(max_length=50, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.brand} - {self.name}"
