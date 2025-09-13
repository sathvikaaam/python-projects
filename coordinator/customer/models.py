from django.db import models

# Create your models here.
class userlogin(models.Model):
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=50)
    utype = models.CharField(max_length=50)


class userreg(models.Model):
    username = models.CharField(max_length=40)
    lastname = models.CharField(max_length=40)
    password = models.CharField(max_length=40)
    emailid = models.CharField(max_length=60)
    mobileno = models.CharField(max_length=20)

class Bustable(models.Model):
    bus_id= models.CharField(max_length=40)
    bus_number = models.CharField(max_length=40)
    capacity = models.CharField(max_length=40)
    bus_type= models.CharField(max_length=60)
    condition= models.CharField(max_length=40)
    make= models.CharField(max_length=40)
    purchase_rate= models.CharField(max_length=40)


class Routetable(models.Model):
    route_id = models.CharField(max_length=40)
    route_name = models.CharField(max_length=40)
    start_point = models.CharField(max_length=40)
    end_point= models.CharField(max_length=60)
    total_distance= models.CharField(max_length=20)
    estimatedtime= models.CharField(max_length=20)


class bus_schedule(models.Model):
    schedule_id = models.CharField(max_length=40)
    bus_id= models.CharField(max_length=40)
    route_id = models.CharField(max_length=40)
    arrival_time= models.CharField(max_length=60)
    departure_time= models.CharField(max_length=20)



class ticketstabel(models.Model):
    ticket_id = models.CharField(max_length=40)
    user_id = models.CharField(max_length=40)
    stop_id = models.CharField(max_length=40)
    stopfrom= models.CharField(max_length=60)
    stopto= models.CharField(max_length=20)
    payment_status= models.CharField(max_length=60)



class Paymenttabel(models.Model):
    payment_id = models.CharField(max_length=40)
    user_id = models.CharField(max_length=40)
    ticket_id = models.CharField(max_length=40)
    amount= models.CharField(max_length=60)
    payment_mode= models.CharField(max_length=20)
    transaction_status= models.CharField(max_length=60)

class Feedbacktabel(models.Model):
    feedback_id = models.CharField(max_length=40)
    user_id = models.CharField(max_length=40)
    bus_id = models.CharField(max_length=40)
    comments= models.CharField(max_length=60)

class Drivertabel(models.Model):
    driver_id = models.CharField(max_length=40)
    name = models.CharField(max_length=40)
    license_number = models.CharField(max_length=40)
    phone= models.CharField(max_length=60)
    email= models.CharField(max_length=20)
    assigned_bus_id= models.CharField(max_length=60)
    status= models.CharField(max_length=20)


class Busmaintenance(models.Model):
    maintenance_id = models.CharField(max_length=40)
    bus_id = models.CharField(max_length=40)
    maientance_type= models.CharField(max_length=40)
    service_date= models.CharField(max_length=60)
    next_date= models.CharField(max_length=20)
    status= models.CharField(max_length=20)

class Trafficcontrol(models.Model):
    tracking_id = models.CharField(max_length=40)
    bus_id = models.CharField(max_length=40)
    current_location = models.CharField(max_length=40)
    sppeed= models.CharField(max_length=60)


class Passtabel(models.Model):
    pass_id = models.CharField(max_length=40)
    user_id = models.CharField(max_length=40)
    pass_type = models.CharField(max_length=40)
    start_date= models.CharField(max_length=60)
    end_date= models.CharField(max_length=20)
    amount= models.CharField(max_length=20)
    status= models.CharField(max_length=20)