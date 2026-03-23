from django.db import models

class FoodCategory(models.Model):
    CategoryName = models.CharField(max_length=50)
    def __str__(self):  # __str__ for Python 3, __unicode__ for Python 2
        return self.CategoryName

class Food(models.Model):
    FoodName = models.CharField(max_length=50)
    description = models.TextField(max_length=500,blank=True)
    CategoryName = models.ForeignKey(FoodCategory, on_delete=models.CASCADE)
    Price = models.FloatField()
    INSTOCK = 'IS'
    SOLDOUT = 'SO'
    STOCK_CHOICES = [
        (INSTOCK, 'IS'),
        (SOLDOUT, 'SO'),
    ]
    Availability = models.CharField(
        max_length=2,
        choices=STOCK_CHOICES,
        default=INSTOCK,
    )
    image = models.ImageField(null=True, blank=True)
    date_created = models.DateTimeField(auto_now_add=True,null=True)
    def __str__(self):  # __str__ for Python 3, __unicode__ for Python 2
        return self.FoodName
    @property
    def imageURL(self):
        try:
            url = "/static/productimages/"+self.image.url
        except:
            url = " "
        return url

class FoodOrders(models.Model):
    method = models.CharField(max_length=50)
    name = models.CharField(max_length=50)
    email = models.CharField(max_length=50)
    tableno = models.CharField(max_length=50)
    comments = models.CharField(max_length=200)
    Subtotal = models.FloatField(null=True)
    Tax = models.FloatField(null=True)
    total = models.FloatField(null=True)
    cart_details = models.TextField(null=True)
    PAID = 'P'
    UNPAID = 'UP'
    STOCK_CHOICES = [
        (PAID, 'P'),
        (UNPAID, 'UP'),
    ]
    Payment_status = models.CharField(
        max_length=2,
        choices=STOCK_CHOICES,
        default=UNPAID,
    )
    date_created= models.DateTimeField(auto_now_add=True,null=True)
    def __int__(self):
        return self.id
