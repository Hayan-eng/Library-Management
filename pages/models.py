from django.db import models

# Create your models here.



class Category(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name
  





class Books(models.Model):

    STATUS_CHOICES = [
        ('available', 'Available'), 
        ('rental', 'Rental'), 
        ('sold', 'Sold'),]


    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    photo_books = models.ImageField(upload_to='photos',null=True, blank=True)
    photo_author = models.ImageField(upload_to='photos',null=True, blank=True)
    pages= models.IntegerField(null=True, blank=True)
    price = models.DecimalField(max_digits=6, decimal_places=2,null=True, blank=True)
    retal_day = models.DecimalField(max_digits=6, decimal_places=2,null=True, blank=True)
    piroud= models.IntegerField(null=True, blank=True)
    total_rental= models.DecimalField(max_digits=6, decimal_places=2,null=True, blank=True)
    active = models.BooleanField(default=True)
    status = models.CharField(max_length=200,choices=STATUS_CHOICES,null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT,null=True, blank=True)

    def __str__(self):
        return self.title