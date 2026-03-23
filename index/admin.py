from django.contrib import admin
from .models import FoodCategory,Food,FoodOrders
admin.site.site_url = "/index"
admin.site.register(FoodCategory)
admin.site.register(Food)
admin.site.register(FoodOrders)
# Register your models here.
