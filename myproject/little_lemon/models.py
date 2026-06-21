from django.db import models

# Create your models here.

class User_login_info(models.Model):
    """Basic model to store user login information."""
    COUNTRY_CHOICES = [
    ('US', 'United States'),
    ('CA', 'Canada'),
    ('UK', 'United Kingdom'),
    ('AU', 'Australia'),
    ('DE', 'Germany'),
    ('DZ', 'Algeria'),
]

    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, null=True, blank=True)
    country = models.CharField(max_length=15, null=True, blank=True,default=None, choices=COUNTRY_CHOICES)
    date_joined = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.username} {self.email}"
    

class Category(models.Model):
    name = models.CharField(max_length=200, unique=True)

    def __str__(self):
        return f"{self.name}"


class Dish(models.Model):

    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(default="No description provided")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name}"




