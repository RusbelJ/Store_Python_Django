from django.db import models
from django.core.validators import MinLengthValidator
from django.utils import timezone
from django.core.validators import MinLengthValidator,MinValueValidator,MaxValueValidator


# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=50)
    sku = models.CharField(max_length=10, validators=[MinLengthValidator(10)])
    descripcion = models.TextField()
    imagen = models.ImageField(null=True, blank=True, upload_to = "imagenes/productos")
    precio = models.DecimalField(max_digits = 10,decimal_places=2)
    fecha_creacion = models.DateTimeField(default=timezone.now)
    calificacion = models.DecimalField(
        max_digits=2,        
        decimal_places=1,    
        default=0,
        blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(5)],
    )

    category = models.ForeignKey("Category", on_delete=models.CASCADE, related_name="productos", null=True)
    

    def __str__(self):
        return f"{self.sku} | {self.name}"

class Category(models.Model):
    name = models.CharField(max_length=50)
    descripcion = models.TextField()

    discount = models.DecimalField(max_digits = 10,decimal_places=2)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"