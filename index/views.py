from django.shortcuts import redirect, render
from django.http import HttpResponse
from .models import *
import json
from django.core import serializers
from collections import Counter
from .forms import CreateOrders
import datetime
from django.core.mail import send_mail
from django.conf import settings

# Save Visitor identity 
visitor=[]
# Save Unique Visitor identity 
unique_visitor = []
# Save Visitor Cart 
visitor_cart = []

# Main home website
def index(request):

    # Get Visitor details
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    
    device_type = ""
    browser_type = ""
    browser_version = ""
    os_type = ""
    os_version = ""
    if request.user_agent.is_mobile:
        device_type = "Mobile"
    if request.user_agent.is_tablet:
        device_type = "Tablet"
    if request.user_agent.is_pc:
        device_type = "PC"
    
    browser_type = request.user_agent.browser.family
    browser_version = request.user_agent.browser.version_string
    os_type = request.user_agent.os.family
    os_version = request.user_agent.os.version_string
    context_visitor = {
        "ip": ip,
        "device_type": device_type,
        "browser_type": browser_type,
        "browser_version": browser_version,
        "os_type":os_type,
        "os_version":os_version,
    }
    if len(visitor_cart) > 0 :
        visitor_exists = []
        for x in range(len(visitor_cart)):
            visitor_exists.append(visitor_cart[x]["visitor"])
        if context_visitor in visitor_exists:
            visitor_cart_filter=[]
            for x in range(len(visitor_cart)):
                if visitor_cart[x]["visitor"] == context_visitor:
                    visitor_cart_filter.append(visitor_cart[x])
                else:
                    pass
            visitor_cart_filter_last = []
            visitor_cart_filter_last.clear()
            visitor_cart_filter_last.append(visitor_cart_filter[-1])
            return render(request,'OFOS/home.html',{"cartitem": visitor_cart_filter_last[0]["cart_item"]})
        else:
            return render(request,'OFOS/home.html')
    else:
        return render(request,'OFOS/home.html')

def get_visitor(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    
    device_type = ""
    browser_type = ""
    browser_version = ""
    os_type = ""
    os_version = ""
    if request.user_agent.is_mobile:
        device_type = "Mobile"
    if request.user_agent.is_tablet:
        device_type = "Tablet"
    if request.user_agent.is_pc:
        device_type = "PC"
    
    browser_type = request.user_agent.browser.family
    browser_version = request.user_agent.browser.version_string
    os_type = request.user_agent.os.family
    os_version = request.user_agent.os.version_string
    context = {
        "ip": ip,
        "device_type": device_type,
        "browser_type": browser_type,
        "browser_version": browser_version,
        "os_type":os_type,
        "os_version":os_version,
    }
    visitor.append(context)
        # initialize a null list      
        # traverse for all elements
    for x in visitor:
            # check if exists in unique_list or not
        if x not in unique_visitor:
                unique_visitor.append(x)

# function for image url route use for product menu
def productimage(image):
    imageurl = "/static/productimages/"+image
    return imageurl

# function to render food menu
def menu(request):
    # Food
    Foods = Food.objects.order_by('id')
    Foods_details = serializers.serialize('json', Foods)
    Foods_details_list= json.loads(Foods_details)
    Foods_details_dict = []
    Foods_details_dict.clear()
    for x in range(len(Foods_details_list)):
        if Foods_details_list[x]['fields']['Availability'] == 'IS':
            availability = 'In Stock'
        else:
            availability = 'Out of Stock'
        context ={
            "id" : Foods_details_list[x]['pk'],
            "FoodName": Foods_details_list[x]['fields']['FoodName'],
            "description": Foods_details_list[x]['fields']['description'],
            "CategoryName": Foods_details_list[x]['fields']['CategoryName'],
            "Price": Foods_details_list[x]['fields']['Price'],
            "Availability": availability,
            "image": productimage(Foods_details_list[x]['fields']['image']),
            "date_created": Foods_details_list[x]['fields']['date_created'],
        }
        Foods_details_dict.append(context)



    # Food Category
    category = FoodCategory.objects.order_by('id')
    category_details = serializers.serialize('json', category)
    category_details_list= json.loads(category_details)
    category_details_dict = []
    category_details_dict.clear()
    for x in range(len(category_details_list)):
        context ={
            "id" : category_details_list[x]['pk'],
            "category": category_details_list[x]['fields']['CategoryName'],
        }
        category_details_dict.append(context)

    # Get Visitor details
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    
    device_type = ""
    browser_type = ""
    browser_version = ""
    os_type = ""
    os_version = ""
    if request.user_agent.is_mobile:
        device_type = "Mobile"
    if request.user_agent.is_tablet:
        device_type = "Tablet"
    if request.user_agent.is_pc:
        device_type = "PC"
    
    browser_type = request.user_agent.browser.family
    browser_version = request.user_agent.browser.version_string
    os_type = request.user_agent.os.family
    os_version = request.user_agent.os.version_string
    context_visitor = {
        "ip": ip,
        "device_type": device_type,
        "browser_type": browser_type,
        "browser_version": browser_version,
        "os_type":os_type,
        "os_version":os_version,
    }
    if len(visitor_cart) > 0 :
        visitor_exists = []
        for x in range(len(visitor_cart)):
            visitor_exists.append(visitor_cart[x]["visitor"])
        if context_visitor in visitor_exists:
            visitor_cart_filter=[]
            for x in range(len(visitor_cart)):
                if visitor_cart[x]["visitor"] == context_visitor:
                    visitor_cart_filter.append(visitor_cart[x])
                else:
                    pass
            visitor_cart_filter_last = []
            visitor_cart_filter_last.clear()
            visitor_cart_filter_last.append(visitor_cart_filter[-1])
            return render(request,'OFOS/menu.html',{"category":category_details_dict,"food":Foods_details_dict,"cartitem": visitor_cart_filter_last[0]["cart_item"]})
        else:
            return render(request,'OFOS/menu.html',{"category":category_details_dict,"food":Foods_details_dict})
    else:
        return render(request,'OFOS/menu.html',{"category":category_details_dict,"food":Foods_details_dict})

# function for visitor to filter menu
def menu_filter(request,pk):
    # Food
    if request.method == "POST":
        if pk == "4":
            Foods = Food.objects.order_by('id')
            print(Foods)
        else:
            Foods = Food.objects.filter(CategoryName=pk)
        Foods_details = serializers.serialize('json', Foods)
        Foods_details_list= json.loads(Foods_details)
        Foods_details_dict = []
        Foods_details_dict.clear()
        for x in range(len(Foods_details_list)):
            if Foods_details_list[x]['fields']['Availability'] == 'IS':
                availability = 'In Stock'
            else:
                availability = 'Out of Stock'
            context ={
                "id" : Foods_details_list[x]['pk'],
                "FoodName": Foods_details_list[x]['fields']['FoodName'],
                "description": Foods_details_list[x]['fields']['description'],
                "CategoryName": Foods_details_list[x]['fields']['CategoryName'],
                "Price": Foods_details_list[x]['fields']['Price'],
                "Availability": availability,
                "image": productimage(Foods_details_list[x]['fields']['image']),
                "date_created": Foods_details_list[x]['fields']['date_created'],
            }
            Foods_details_dict.append(context)



    # Food Category
    category = FoodCategory.objects.order_by('id')
    category_details = serializers.serialize('json', category)
    category_details_list= json.loads(category_details)
    category_details_dict = []
    category_details_dict.clear()
    for x in range(len(category_details_list)):
        context ={
            "id" : category_details_list[x]['pk'],
            "category": category_details_list[x]['fields']['CategoryName'],
        }
        category_details_dict.append(context)

    # Get Visitor details
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    
    device_type = ""
    browser_type = ""
    browser_version = ""
    os_type = ""
    os_version = ""
    if request.user_agent.is_mobile:
        device_type = "Mobile"
    if request.user_agent.is_tablet:
        device_type = "Tablet"
    if request.user_agent.is_pc:
        device_type = "PC"
    
    browser_type = request.user_agent.browser.family
    browser_version = request.user_agent.browser.version_string
    os_type = request.user_agent.os.family
    os_version = request.user_agent.os.version_string
    context_visitor = {
        "ip": ip,
        "device_type": device_type,
        "browser_type": browser_type,
        "browser_version": browser_version,
        "os_type":os_type,
        "os_version":os_version,
    }
    if len(visitor_cart) > 0 :
        visitor_exists = []
        for x in range(len(visitor_cart)):
            visitor_exists.append(visitor_cart[x]["visitor"])
        if context_visitor in visitor_exists:
            visitor_cart_filter=[]
            for x in range(len(visitor_cart)):
                if visitor_cart[x]["visitor"] == context_visitor:
                    visitor_cart_filter.append(visitor_cart[x])
                else:
                    pass
            visitor_cart_filter_last = []
            visitor_cart_filter_last.clear()
            visitor_cart_filter_last.append(visitor_cart_filter[-1])
            return render(request,'OFOS/menu.html',{"category":category_details_dict,"food":Foods_details_dict,"cartitem": visitor_cart_filter_last[0]["cart_item"]})
        else:
            return render(request,'OFOS/menu.html',{"category":category_details_dict,"food":Foods_details_dict})
    else:
        return render(request,'OFOS/menu.html',{"category":category_details_dict,"food":Foods_details_dict})

def contact(request):

    # Get Visitor details
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    
    device_type = ""
    browser_type = ""
    browser_version = ""
    os_type = ""
    os_version = ""
    if request.user_agent.is_mobile:
        device_type = "Mobile"
    if request.user_agent.is_tablet:
        device_type = "Tablet"
    if request.user_agent.is_pc:
        device_type = "PC"
    
    browser_type = request.user_agent.browser.family
    browser_version = request.user_agent.browser.version_string
    os_type = request.user_agent.os.family
    os_version = request.user_agent.os.version_string
    context_visitor = {
        "ip": ip,
        "device_type": device_type,
        "browser_type": browser_type,
        "browser_version": browser_version,
        "os_type":os_type,
        "os_version":os_version,
    }
    if len(visitor_cart) > 0 :
        visitor_exists = []
        for x in range(len(visitor_cart)):
            visitor_exists.append(visitor_cart[x]["visitor"])
        if context_visitor in visitor_exists:
            visitor_cart_filter=[]
            for x in range(len(visitor_cart)):
                if visitor_cart[x]["visitor"] == context_visitor:
                    visitor_cart_filter.append(visitor_cart[x])
                else:
                    pass
            visitor_cart_filter_last = []
            visitor_cart_filter_last.clear()
            visitor_cart_filter_last.append(visitor_cart_filter[-1])
            return render(request,'OFOS/contact.html',{"cartitem": visitor_cart_filter_last[0]["cart_item"]})
        else:
            return render(request,'OFOS/contact.html')
    else:
        return render(request,'OFOS/contact.html')

def cart(request):
    return render(request,'OFOS/cart.html')

def success(request):
    return render(request,'OFOS/success.html')

def emptycart(request):
    return render(request,'OFOS/empty-cart.html')

pk_dict = []
def addcart(request,pk):
    if request.method == 'POST':
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    
    device_type = ""
    browser_type = ""
    browser_version = ""
    os_type = ""
    os_version = ""
    if request.user_agent.is_mobile:
        device_type = "Mobile"
    if request.user_agent.is_tablet:
        device_type = "Tablet"
    if request.user_agent.is_pc:
        device_type = "PC"
    
    browser_type = request.user_agent.browser.family
    browser_version = request.user_agent.browser.version_string
    os_type = request.user_agent.os.family
    os_version = request.user_agent.os.version_string
    context_visitor = {
        "ip": ip,
        "device_type": device_type,
        "browser_type": browser_type,
        "browser_version": browser_version,
        "os_type":os_type,
        "os_version":os_version,
    }
    context_cart = {
            "visitor" : context_visitor,
            "food_id" : pk,
        }
    pk_dict.append(context_cart)
    filter_cart = []
    filter_cart.clear
    for x in range(len(pk_dict)):
        if pk_dict[x]["visitor"] == context_visitor:
            filter_cart.append(pk_dict[x])
        else:
            pass
    unique_cart = []
    unique_cart.clear   
    for x in filter_cart:
         if x not in unique_cart:
                unique_cart.append(x)
    total_cart = []
    total_cart.clear
    for x in range(len(unique_cart)):
        for unique_cart[x] in filter_cart:
            Foods_details = Food.objects.filter(pk=unique_cart[x]["food_id"])
            food_details = serializers.serialize('json', Foods_details)
            food_details_list= json.loads(food_details)
            context = {
                "visitor": unique_cart[x]["visitor"],
                "food": unique_cart[x]["food_id"],
                "quantity": filter_cart.count(unique_cart[x]),
                "FoodName": food_details_list[0]["fields"]["FoodName"],
                "description": food_details_list[0]['fields']['description'],
                "CategoryName": food_details_list[0]['fields']['CategoryName'],
                "Price": food_details_list[0]['fields']['Price'],
                "image": productimage(food_details_list[0]['fields']['image']),
            }
            total_cart.append(context)
    unique_total_cart = []
    unique_total_cart.clear
    for x in total_cart:
         if x not in unique_total_cart:
                unique_total_cart.append(x)
    visitor_cart_contect = {
        "add_to_cart_times":+1,
        "visitor": unique_total_cart[0]["visitor"],
        "cart_item": unique_total_cart,
    }
    visitor_cart.append(visitor_cart_contect)
    visitor_cart_filter = []
    visitor_cart_filter.clear()
    for x in range(len(visitor_cart)):
        if visitor_cart[x]["visitor"] == context_visitor:
            visitor_cart_filter.append(visitor_cart[x])
        else:
            pass
    visitor_cart_filter_last = []
    visitor_cart_filter_last.clear()
    visitor_cart_filter_last.append(visitor_cart_filter[-1])
    return redirect(menu)

def delcart(request,pk):
    if request.method == 'POST':
        # Get Visitor details
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        
        device_type = ""
        browser_type = ""
        browser_version = ""
        os_type = ""
        os_version = ""
        if request.user_agent.is_mobile:
            device_type = "Mobile"
        if request.user_agent.is_tablet:
            device_type = "Tablet"
        if request.user_agent.is_pc:
            device_type = "PC"
        
        browser_type = request.user_agent.browser.family
        browser_version = request.user_agent.browser.version_string
        os_type = request.user_agent.os.family
        os_version = request.user_agent.os.version_string
        context_visitor = {
            "ip": ip,
            "device_type": device_type,
            "browser_type": browser_type,
            "browser_version": browser_version,
            "os_type":os_type,
            "os_version":os_version,
        }
        if len(visitor_cart) > 0 :
            visitor_exists = []
            leftover_cart_item = []
            leftover_cart_item.clear()
            for x in range(len(visitor_cart)):
                visitor_exists.append(visitor_cart[x]["visitor"])
            if context_visitor in visitor_exists:
                visitor_cart_filter=[]
                for x in range(len(visitor_cart)):
                    if visitor_cart[x]["visitor"] == context_visitor:
                        visitor_cart_filter.append(visitor_cart[x])
                    else:
                        pass
                visitor_cart_filter_last = []
                visitor_cart_filter_last.clear()
                visitor_cart_filter_last.append(visitor_cart_filter[-1])
                for x in range(len(visitor_cart_filter_last[0]["cart_item"])):
                    if visitor_cart_filter_last[0]["cart_item"][x]["food"] != pk:
                        leftover_cart_item.append(visitor_cart_filter_last[0]["cart_item"][x])
            leftover_cart_item_context = {
                "add_to_cart_times":+1,
                "visitor": visitor_cart_filter_last[0]["visitor"],
                "cart_item": leftover_cart_item,               
            }
            visitor_cart.append(leftover_cart_item_context)
            for x in list(pk_dict):
                if x['food_id'] == pk and x['visitor'] == context_visitor:
                    pk_dict.remove(x)
                print(x['food_id'])
            return redirect(menu)

def checkout(request):

    # Get Visitor details
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    
    device_type = ""
    browser_type = ""
    browser_version = ""
    os_type = ""
    os_version = ""
    if request.user_agent.is_mobile:
        device_type = "Mobile"
    if request.user_agent.is_tablet:
        device_type = "Tablet"
    if request.user_agent.is_pc:
        device_type = "PC"
    
    browser_type = request.user_agent.browser.family
    browser_version = request.user_agent.browser.version_string
    os_type = request.user_agent.os.family
    os_version = request.user_agent.os.version_string
    context_visitor = {
        "ip": ip,
        "device_type": device_type,
        "browser_type": browser_type,
        "browser_version": browser_version,
        "os_type":os_type,
        "os_version":os_version,
    }
    if len(visitor_cart) > 0 :
        visitor_exists = []
        for x in range(len(visitor_cart)):
            visitor_exists.append(visitor_cart[x]["visitor"])
        if context_visitor in visitor_exists:
            visitor_cart_filter=[]
            for x in range(len(visitor_cart)):
                if visitor_cart[x]["visitor"] == context_visitor:
                    visitor_cart_filter.append(visitor_cart[x])
                else:
                    pass
            visitor_cart_filter_last = []
            visitor_cart_filter_last.clear()
            visitor_cart_filter_last.append(visitor_cart_filter[-1])
            if len(visitor_cart_filter_last[0]["cart_item"]) > 0:
                checkout_cart_dict = []
                checkout_cart_dict.clear()
                checkout_cart_subtotal_dict = []
                checkout_cart_subtotal_dict.clear()
                subtotal = 0
                for x in range(len(visitor_cart_filter_last[0]["cart_item"])):
                    checkout_cart = {
                        "visitor": visitor_cart_filter_last[0]["cart_item"][x]["visitor"],
                        "food": visitor_cart_filter_last[0]["cart_item"][x]["food"],
                        "quantity": visitor_cart_filter_last[0]["cart_item"][x]["quantity"],
                        "FoodName": visitor_cart_filter_last[0]["cart_item"][x]["FoodName"],
                        "description": visitor_cart_filter_last[0]["cart_item"][x]["description"],
                        "CategoryName": visitor_cart_filter_last[0]["cart_item"][x]["CategoryName"],
                        "FoodName": visitor_cart_filter_last[0]["cart_item"][x]["FoodName"],
                        "Price": visitor_cart_filter_last[0]["cart_item"][x]["Price"],
                        "image": visitor_cart_filter_last[0]["cart_item"][x]["image"],
                        "total_price":round(visitor_cart_filter_last[0]["cart_item"][x]["Price"]*visitor_cart_filter_last[0]["cart_item"][x]["quantity"],3),
                    }
                    checkout_cart_dict.append(checkout_cart)
                for x in range(len(visitor_cart_filter_last[0]["cart_item"])):
                    total_price = visitor_cart_filter_last[0]["cart_item"][x]["Price"]*visitor_cart_filter_last[0]["cart_item"][x]["quantity"]
                    subtotal = subtotal + total_price
                checkout_cart_subtotal = {
                    "subtotal": round(subtotal,3),
                    "subtotal_tax": round(subtotal *0.10,3),
                    "subtotal_after_tax": round(subtotal + (subtotal *0.10),3)
                }
                checkout_cart_subtotal_dict.append(checkout_cart_subtotal)
                return render(request,'OFOS/cart.html',{"cartitem": checkout_cart_dict,"checkout_cart_subtotal":checkout_cart_subtotal_dict})
            else:
                return render(request,'OFOS/empty-cart.html')
        else:
            return render(request,'OFOS/empty-cart.html')
    else:
        return render(request,'OFOS/empty-cart.html')

def delcart_checkout(request,pk):
    if request.method=='POST':
        # Get Visitor details
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        
        device_type = ""
        browser_type = ""
        browser_version = ""
        os_type = ""
        os_version = ""
        if request.user_agent.is_mobile:
            device_type = "Mobile"
        if request.user_agent.is_tablet:
            device_type = "Tablet"
        if request.user_agent.is_pc:
            device_type = "PC"
        
        browser_type = request.user_agent.browser.family
        browser_version = request.user_agent.browser.version_string
        os_type = request.user_agent.os.family
        os_version = request.user_agent.os.version_string
        context_visitor = {
            "ip": ip,
            "device_type": device_type,
            "browser_type": browser_type,
            "browser_version": browser_version,
            "os_type":os_type,
            "os_version":os_version,
        }
        if len(visitor_cart) > 0 :
            visitor_exists = []
            leftover_cart_item = []
            leftover_cart_item.clear()
            for x in range(len(visitor_cart)):
                visitor_exists.append(visitor_cart[x]["visitor"])
            if context_visitor in visitor_exists:
                visitor_cart_filter=[]
                for x in range(len(visitor_cart)):
                    if visitor_cart[x]["visitor"] == context_visitor:
                        visitor_cart_filter.append(visitor_cart[x])
                    else:
                        pass
                visitor_cart_filter_last = []
                visitor_cart_filter_last.clear()
                visitor_cart_filter_last.append(visitor_cart_filter[-1])
                for x in range(len(visitor_cart_filter_last[0]["cart_item"])):
                    if visitor_cart_filter_last[0]["cart_item"][x]["food"] != pk:
                        leftover_cart_item.append(visitor_cart_filter_last[0]["cart_item"][x])
            leftover_cart_item_context = {
                "add_to_cart_times":+1,
                "visitor": visitor_cart_filter_last[0]["visitor"],
                "cart_item": leftover_cart_item,               
            }
            visitor_cart.append(leftover_cart_item_context)
            for x in list(pk_dict):
                if x['food_id'] == pk and x['visitor'] == context_visitor:
                    pk_dict.remove(x)
                print(x['food_id'])
            return redirect(checkout)

def delcart_home(request,pk):
    if request.method=='POST':
        # Get Visitor details
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        
        device_type = ""
        browser_type = ""
        browser_version = ""
        os_type = ""
        os_version = ""
        if request.user_agent.is_mobile:
            device_type = "Mobile"
        if request.user_agent.is_tablet:
            device_type = "Tablet"
        if request.user_agent.is_pc:
            device_type = "PC"
        
        browser_type = request.user_agent.browser.family
        browser_version = request.user_agent.browser.version_string
        os_type = request.user_agent.os.family
        os_version = request.user_agent.os.version_string
        context_visitor = {
            "ip": ip,
            "device_type": device_type,
            "browser_type": browser_type,
            "browser_version": browser_version,
            "os_type":os_type,
            "os_version":os_version,
        }
        if len(visitor_cart) > 0 :
            visitor_exists = []
            leftover_cart_item = []
            leftover_cart_item.clear()
            for x in range(len(visitor_cart)):
                visitor_exists.append(visitor_cart[x]["visitor"])
            if context_visitor in visitor_exists:
                visitor_cart_filter=[]
                for x in range(len(visitor_cart)):
                    if visitor_cart[x]["visitor"] == context_visitor:
                        visitor_cart_filter.append(visitor_cart[x])
                    else:
                        pass
                visitor_cart_filter_last = []
                visitor_cart_filter_last.clear()
                visitor_cart_filter_last.append(visitor_cart_filter[-1])
                for x in range(len(visitor_cart_filter_last[0]["cart_item"])):
                    if visitor_cart_filter_last[0]["cart_item"][x]["food"] != pk:
                        leftover_cart_item.append(visitor_cart_filter_last[0]["cart_item"][x])
            leftover_cart_item_context = {
                "add_to_cart_times":+1,
                "visitor": visitor_cart_filter_last[0]["visitor"],
                "cart_item": leftover_cart_item,               
            }
            visitor_cart.append(leftover_cart_item_context)
            for x in list(pk_dict):
                if x['food_id'] == pk and x['visitor'] == context_visitor:
                    pk_dict.remove(x)
                print(x['food_id'])
            return redirect(index)

def delcart_contact(request,pk):
    if request.method=='POST':
        # Get Visitor details
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        
        device_type = ""
        browser_type = ""
        browser_version = ""
        os_type = ""
        os_version = ""
        if request.user_agent.is_mobile:
            device_type = "Mobile"
        if request.user_agent.is_tablet:
            device_type = "Tablet"
        if request.user_agent.is_pc:
            device_type = "PC"
        
        browser_type = request.user_agent.browser.family
        browser_version = request.user_agent.browser.version_string
        os_type = request.user_agent.os.family
        os_version = request.user_agent.os.version_string
        context_visitor = {
            "ip": ip,
            "device_type": device_type,
            "browser_type": browser_type,
            "browser_version": browser_version,
            "os_type":os_type,
            "os_version":os_version,
        }
        if len(visitor_cart) > 0 :
            visitor_exists = []
            leftover_cart_item = []
            leftover_cart_item.clear()
            for x in range(len(visitor_cart)):
                visitor_exists.append(visitor_cart[x]["visitor"])
            if context_visitor in visitor_exists:
                visitor_cart_filter=[]
                for x in range(len(visitor_cart)):
                    if visitor_cart[x]["visitor"] == context_visitor:
                        visitor_cart_filter.append(visitor_cart[x])
                    else:
                        pass
                visitor_cart_filter_last = []
                visitor_cart_filter_last.clear()
                visitor_cart_filter_last.append(visitor_cart_filter[-1])
                for x in range(len(visitor_cart_filter_last[0]["cart_item"])):
                    if visitor_cart_filter_last[0]["cart_item"][x]["food"] != pk:
                        leftover_cart_item.append(visitor_cart_filter_last[0]["cart_item"][x])
            leftover_cart_item_context = {
                "add_to_cart_times":+1,
                "visitor": visitor_cart_filter_last[0]["visitor"],
                "cart_item": leftover_cart_item,               
            }
            visitor_cart.append(leftover_cart_item_context)
            for x in list(pk_dict):
                if x['food_id'] == pk and x['visitor'] == context_visitor:
                    pk_dict.remove(x)
                print(x['food_id'])
            return redirect(contact)

def pluscart(request,pk):
    if "minus" in request.POST:
    # Get Visitor details
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        
        device_type = ""
        browser_type = ""
        browser_version = ""
        os_type = ""
        os_version = ""
        if request.user_agent.is_mobile:
            device_type = "Mobile"
        if request.user_agent.is_tablet:
            device_type = "Tablet"
        if request.user_agent.is_pc:
            device_type = "PC"
        
        browser_type = request.user_agent.browser.family
        browser_version = request.user_agent.browser.version_string
        os_type = request.user_agent.os.family
        os_version = request.user_agent.os.version_string
        context_visitor = {
            "ip": ip,
            "device_type": device_type,
            "browser_type": browser_type,
            "browser_version": browser_version,
            "os_type":os_type,
            "os_version":os_version,
        }
        minus_context_dict = []
        minus_context_item_dict = []
        minus_context_dict.clear
        minus_context_item_dict.clear
        for x in range(len(visitor_cart)):
            if visitor_cart[x]["visitor"] == context_visitor:
                minus_context_dict.append(visitor_cart[x])
            else:
                pass
        minus_cart = minus_context_dict[-1]
        for x in range(len(minus_cart["cart_item"])):
            if minus_cart["cart_item"][x]["food"] == pk and minus_cart["cart_item"][x]["quantity"] > 1:
                minus_cart_context = {
                    "visitor": minus_cart["cart_item"][x]["visitor"],
                    "food": minus_cart["cart_item"][x]["food"],
                    "quantity": minus_cart["cart_item"][x]["quantity"]-1,
                    "FoodName": minus_cart["cart_item"][x]["FoodName"],
                    "description": minus_cart["cart_item"][x]["description"],
                    "CategoryName": minus_cart["cart_item"][x]["CategoryName"],
                    "Price": minus_cart["cart_item"][x]["Price"],
                    "image": minus_cart["cart_item"][x]["image"],
                }
                minus_context_item_dict.append(minus_cart_context)
            elif minus_cart["cart_item"][x]["food"] != pk:
                minus_cart_context = {
                    "visitor": minus_cart["cart_item"][x]["visitor"],
                    "food": minus_cart["cart_item"][x]["food"],
                    "quantity": minus_cart["cart_item"][x]["quantity"],
                    "FoodName": minus_cart["cart_item"][x]["FoodName"],
                    "description": minus_cart["cart_item"][x]["description"],
                    "CategoryName": minus_cart["cart_item"][x]["CategoryName"],
                    "Price": minus_cart["cart_item"][x]["Price"],
                    "image": minus_cart["cart_item"][x]["image"],
                }
                minus_context_item_dict.append(minus_cart_context)
        minus_cart_item = {
            "add_to_cart_times": +1,
            "visitor": minus_cart["visitor"],
            "cart_item": minus_context_item_dict,
        }
        visitor_cart.append(minus_cart_item)
        context_cart_minus={
            "visitor" : context_visitor,
            "food_id" : pk,           
        }
        pk_dict.remove(context_cart_minus)
        def get_id(pk_dict):
            return pk_dict.get('food_id')
        pk_dict.sort(key=get_id)
        print(pk_dict)
        return redirect(checkout)
    elif "plus" in request.POST:
    # Get Visitor details
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        
        device_type = ""
        browser_type = ""
        browser_version = ""
        os_type = ""
        os_version = ""
        if request.user_agent.is_mobile:
            device_type = "Mobile"
        if request.user_agent.is_tablet:
            device_type = "Tablet"
        if request.user_agent.is_pc:
            device_type = "PC"
        
        browser_type = request.user_agent.browser.family
        browser_version = request.user_agent.browser.version_string
        os_type = request.user_agent.os.family
        os_version = request.user_agent.os.version_string
        context_visitor = {
            "ip": ip,
            "device_type": device_type,
            "browser_type": browser_type,
            "browser_version": browser_version,
            "os_type":os_type,
            "os_version":os_version,
        }
        plus_context_dict = []
        plus_context_item_dict = []
        plus_context_dict.clear
        plus_context_item_dict.clear
        for x in range(len(visitor_cart)):
            if visitor_cart[x]["visitor"] == context_visitor:
                plus_context_dict.append(visitor_cart[x])
            else:
                pass
        plus_cart = plus_context_dict[-1]
        for x in range(len(plus_cart["cart_item"])):
            if plus_cart["cart_item"][x]["food"] == pk:
                plus_cart_context = {
                    "visitor": plus_cart["cart_item"][x]["visitor"],
                    "food": plus_cart["cart_item"][x]["food"],
                    "quantity": plus_cart["cart_item"][x]["quantity"]+1,
                    "FoodName": plus_cart["cart_item"][x]["FoodName"],
                    "description": plus_cart["cart_item"][x]["description"],
                    "CategoryName": plus_cart["cart_item"][x]["CategoryName"],
                    "Price": plus_cart["cart_item"][x]["Price"],
                    "image": plus_cart["cart_item"][x]["image"],
                }
                plus_context_item_dict.append(plus_cart_context)
            else:
                plus_cart_context = {
                    "visitor": plus_cart["cart_item"][x]["visitor"],
                    "food": plus_cart["cart_item"][x]["food"],
                    "quantity": plus_cart["cart_item"][x]["quantity"],
                    "FoodName": plus_cart["cart_item"][x]["FoodName"],
                    "description": plus_cart["cart_item"][x]["description"],
                    "CategoryName": plus_cart["cart_item"][x]["CategoryName"],
                    "Price": plus_cart["cart_item"][x]["Price"],
                    "image": plus_cart["cart_item"][x]["image"],
                }
                plus_context_item_dict.append(plus_cart_context)            
        plus_cart_item = {
            "add_to_cart_times": +1,
            "visitor": plus_cart["visitor"],
            "cart_item": plus_context_item_dict,
        }
        context_cart_plus={
            "visitor" : context_visitor,
            "food_id" : pk,           
        }
        visitor_cart.append(plus_cart_item)
        pk_dict.append(context_cart_plus)
        print(pk_dict)
        return redirect(checkout)

def done_checkout(request):
    if request.method == "GET" and "proceed" in request.GET:
    # Get Visitor details
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        
        device_type = ""
        browser_type = ""
        browser_version = ""
        os_type = ""
        os_version = ""
        if request.user_agent.is_mobile:
            device_type = "Mobile"
        if request.user_agent.is_tablet:
            device_type = "Tablet"
        if request.user_agent.is_pc:
            device_type = "PC"
        
        browser_type = request.user_agent.browser.family
        browser_version = request.user_agent.browser.version_string
        os_type = request.user_agent.os.family
        os_version = request.user_agent.os.version_string
        context_visitor = {
            "ip": ip,
            "device_type": device_type,
            "browser_type": browser_type,
            "browser_version": browser_version,
            "os_type":os_type,
            "os_version":os_version,
        }
        
        done_checkout_cart_context = []
        done_checkout_cart_context.clear

        for x in range(len(visitor_cart)):
            if visitor_cart[x]["visitor"] == context_visitor:
                done_checkout_cart_context.append(visitor_cart[x])
        if 'takeaway' in request.GET:
            method = 'takeaway'
        else: 
            method = 'dinein'
        done_checkout_context = {
            'method' : method,
            'name' : request.GET['name'],
            'email' : request.GET['email'],
            'tableno' : request.GET['tableno'],
            'comments' : request.GET['comments'],
            'Subtotal' : float(request.GET['Subtotal']),
            'Tax' : float(request.GET['Tax']),
            'total' : float(request.GET['total']),
            'cart_details': done_checkout_cart_context[-1],
            'Payment_status': 'UP'
        }
        form = CreateOrders(done_checkout_context)
        if form.is_valid:

            obj = form.save()
        else:
            print("Order form creation is not valid")

        #Reset Cart
        for x in list(visitor_cart):
            if x['visitor'] == context_visitor:
                visitor_cart.remove(x)
        for x in list(pk_dict):
            if x['visitor'] == context_visitor:
                pk_dict.remove(x)
        
        email_cart = done_checkout_cart_context[-1]

        email_cart_items_list  = email_cart['cart_item']

        email_cart_item_list_final = ''
        for x in range(len(email_cart_items_list)):
            email_cart_item_list = '\n'+'Item No.'+str(x+1)+'\n'+'Food name: '+email_cart_items_list[x]['FoodName']+'\n'+'Description: '+email_cart_items_list[x]['description']+'\n'+'Quantity: '+str(email_cart_items_list[x]['quantity'])+'\n'+'Price: '+'RM '+str(email_cart_items_list[x]['Price']*email_cart_items_list[x]['quantity'])+'\n'
            email_cart_item_list_final += email_cart_item_list
        


        send_mail(
            subject='Order Invoice from BURGRILL #F'+str(obj.pk),
            message='Order Details\nMethod : '+method+"\n"+"Customer name : "+request.GET['name']+"\n"
            +"Customer email : "+request.GET['email']+"\n"+"Table No : "+request.GET['tableno']+"\n"
            +"Comments : "+request.GET['comments']+"\n"+"Subtotal : "+'RM '+request.GET['Subtotal']+"\n"
            +"Tax : "+'RM '+request.GET['Tax']+"\n"
            +"Total : "+'RM '+request.GET['total']+"\n"+email_cart_item_list_final,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[request.GET['email']])
        return render(request,"OFOS/success.html",{"done_checkout":done_checkout_context,"pk":obj.pk, "datetime":datetime.datetime.now()})
    else:
        return redirect(menu)
