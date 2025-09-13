import smtplib

from django.shortcuts import render, redirect

from customer.models import userlogin

from customer.models import userreg,Bustable,Routetable,bus_schedule,ticketstabel,Paymenttabel,Feedbacktabel,Drivertabel,Busmaintenance,Trafficcontrol,Passtabel
from django.urls import reverse


# Create your views here.
def logcheck(request):
    if request.method=="POST":
        username=request.POST.get('t1')
        password = request.POST.get('t2')
        count=userlogin.objects.filter(username=username).count()
        if count>=1:
            udata=userlogin.objects.get(username=username)
            request.session['username']=username
            upass=udata.password
            utype=udata.utype
            if upass==password:
                if utype=='coordinator':
                    return render(request,'admin_home.html')
                if utype=='customer':
                    return render(request,'customer_home.html')
                if utype == 'staff':
                    return render(request, 'staff_home.html')

            else:
                return render(request,'brts.html',{'msg':'invalid password'})
        else:
            return render(request, 'brts.html', {'msg': 'invalid username'})

    return render(request,'brts.html')

def showlogin(request):
    return render(request,"brts.html")

def showindex(request):
    return render(request,"index5.html")

def showadmin_home(request):
    return render(request,"admin_home.html")

def showstaff_home(request):
    return render(request,"staff_home.html")
def showcustomer_home(request):
    return render(request,"customer_home.html")

def changepassword(request):
    uname=request.session['username']
    if request.method == 'POST':
        currentpass = request.POST.get('t1', '')
        newpass = request.POST.get('t2', '')
        confirmpass = request.POST.get('t3', '')

        ucheck = userlogin.objects.filter(username=uname).values()
        for a in ucheck:
            u = a['username']
            p = a['password']
            if u == uname and currentpass == p:
                if newpass == confirmpass:
                    userlogin.objects.filter(username=uname).update(password=newpass)
                    base_url=reverse('logcheck')
                    msg='password has been changed successfully'
                    return redirect(base_url,msg=msg)
                else:
                    return render(request, 'changepassword.html',{'msg': 'both the usename and password are incorrect'})
            else:
                return render(request, 'changepassword.html',{'msg': 'invalid username'})
    return render(request, 'changepassword.html')


def insertuserreg(request):
    if request.method == "POST":
        s1 = request.POST.get('t1')
        s2 = request.POST.get('t2')
        s3 = request.POST.get('t3')
        s4 = request.POST.get('t4')
        s5 = request.POST.get('t5')

        userreg.objects.create(username=s1, lastname=s2,password=s3,emailid=s4,mobileno=s5)
        userlogin.objects.create(username=s4,password=s3,utype='customer')
        return render(request,"userreginfo.html")
    return render(request, "userreginfo.html")


def showuserreg(request):
    userdict=userreg.objects.all()
    return render(request,"viewuserreg.html",{'userdict':userdict})

def userreg_del(request,pk):
    id=userreg.objects.get(id=pk)
    id.delete()
    userdict=userreg.objects.all()
    return render(request,'viewuserreg.html',{'userdict':userdict})




def insertBustable(request):
    if request.method == "POST":
        s1 = request.POST.get('t1')
        s2 = request.POST.get('t2')
        s3 = request.POST.get('t3')
        s4 = request.POST.get('t4')
        s5 = request.POST.get('t5')
        s6 = request.POST.get('t6')
        s7 = request.POST.get('t7')
        Bustable.objects.create(bus_id=s1,bus_number=s2,capacity=s3,bus_type=s4,condition=s5,make=s6,purchase_rate=s7)
        p = Bustable.objects.all().order_by('id').last()
        pid = int(p.bus_id) + 1
        return render(request,"Bustableinfo.html",{'pid':pid})
    p = Bustable.objects.all().order_by('id').last()
    pid = int(p.bus_id) + 1
    return render(request, "Bustableinfo.html", {'pid': pid})

def showBustable(request):
    userdict=Bustable.objects.all()
    return render(request,"viewsBustable.html",{'userdict':userdict})

def Bustable_del(request,pk):
    id=Bustable.objects.get(id=pk)
    id.delete()
    userdict=Bustable.objects.all()
    return render(request,'viewBustable.html',{'userdict':userdict})



def insertRoutetable(request):
    if request.method == "POST":
        s1 = request.POST.get('t1')
        s2 = request.POST.get('t2')
        s3 = request.POST.get('t3')
        s4 = request.POST.get('t4')
        s5 = request.POST.get('t5')
        s6 = request.POST.get('t6')
        Routetable.objects.create(route_id=s1,route_name=s2,start_point=s3,end_point=s4,total_distance=s5,estimatedtime=s6)
        p = Routetable.objects.all().order_by('id').last()
        pid = int(p.route_id) + 1
        return render(request,"Routetableinfo.html",{'pid' : pid})
    p = Routetable.objects.all().order_by('id').last()
    pid = int(p.route_id) + 1
    return render(request, "Routetableinfo.html",{'pid': pid})

def showRoutetable(request):
    userdict=Routetable.objects.all()
    return render(request,"viewRoutetable.html",{'userdict':userdict})

def routetable_del(request,pk):
    id=Routetable.objects.get(id=pk)
    id.delete()
    userdict=Routetable.objects.all()
    return render(request,'viewroutetable.html',{'userdict':userdict})


def insertbus_schedule(request):
    if request.method == "POST":
        s1 = request.POST.get('t1')
        s2 = request.POST.get('t2')
        s3 = request.POST.get('t3')
        s4 = request.POST.get('t4')
        s5 = request.POST.get('t5')
        bus_schedule.objects.create(schedule_id=s1,route_id=s2, bus_id=s3, arrival_time=s4, departure_time=s5)
        p = bus_schedule.objects.all().order_by('id').last()
        pid = int(p.schedule_id) + 1
        return render(request,"Busscheduleinfo.html",{'pid':pid})
    p = bus_schedule.objects.all().order_by('id').last()
    pid = int(p.schedule_id) + 1
    return render(request, "Busscheduleinfo.html" ,{'pid':pid})

def showbus_schedule(request):
    userdict=bus_schedule.objects.all()
    return render(request,"view_busschedule.html",{'userdict':userdict})

def citisenshowbus_schedule(request):
    userdict=bus_schedule.objects.all()
    return render(request,"ctview_busschedule.html",{'userdict':userdict})

def busschedule_del(request,pk):
    id=bus_schedule.objects.get(id=pk)
    id.delete()
    userdict=bus_schedule.objects.all()
    return render(request,'viewBusschedule.html',{'userdict':userdict})


def insertTickettabel(request):
    if request.method == "POST":
        s1 = request.POST.get('t1')
        s2 = request.POST.get('t2')
        s3 = request.POST.get('t3')
        s4 = request.POST.get('t4')
        s5 = request.POST.get('t5')
        s6 = request.POST.get('t6')


        ticketstabel.objects.create(ticket_id=s1, user_id=s2, stop_id=s3, stopfrom=s4,stopto=s5,payment_status=s6)

        return render(request,"qr.html")
    p = ticketstabel.objects.all().order_by('id').last()
    pid = int(p.ticket_id) + 1
    return render(request, "Tickettable.html",{'pid':pid})

def showTickettabel(request):
    userdict=ticketstabel.objects.all()
    return render(request,"viewTickettabel.html",{'userdict':userdict})

def tickettabel_del(request,pk):
    id=ticketstabel.objects.get(id=pk)
    id.delete()
    userdict=ticketstabel.objects.all()
    return render(request,'viewTickettabel.html',{'userdict':userdict})


def insertPaymenttabel(request):
    if request.method == "POST":
        s1 = request.POST.get('t1')
        s2 = request.POST.get('t2')
        s3 = request.POST.get('t3')
        s4 = request.POST.get('t4')
        s5 = request.POST.get('t5')
        Paymenttabel.objects.create(payment_id=s1, user_id=s2, ticket_id=s3, amount=s4,payment_mode=s5,transcation_status=s6)
        return redirect('qr')
    p = Paymenttabel.objects.all().order_by('id').last()
    pid = int(p.payment_id) + 1
    return render(request, "paymenttable.html",{'pid':pid})

def showPaymenttabel(request):
    userdict=Paymenttabel.objects.all()
    return render(request,"viewPaymenttabel.html",{'userdict':userdict})


def paymenttabel_del(request,pk):
    id=Paymenttabel.objects.get(id=pk)
    id.delete()
    userdict=Paymenttabel.objects.all()
    return render(request,'viewPaymenttabel.html',{'userdict':userdict})


def insertFeedbacktabel(request):
    uname = request.session['username']
    if request.method == "POST":
        s1 = request.POST.get('t1')
        s2 = request.POST.get('t2')
        s3 = request.POST.get('t3')
        s4 = request.POST.get('t4')
        Feedbacktabel.objects.create(feedback_id=s1, user_id=s2, bus_id=s3, comments=s4)
        p = Feedbacktabel.objects.all().order_by('id').last()
        pid = int(p.feedback_id) + 1
        return render(request,"Feedbacktable..html",{'pid':pid, 'uname':uname})
    p = Feedbacktabel.objects.all().order_by('id').last()
    pid = int(p.feedback_id) + 1
    return render(request, "Feedbacktable..html",{'pid':pid, 'uname':uname})

def showFeedbacktabel(request):
    userdict=Feedbacktabel.objects.all()
    return render(request,"viewFeedbacktabel.html",{'userdict':userdict})

def feedbacktabel_del(request,pk):
    id=Feedbacktabel.objects.get(id=pk)
    id.delete()
    userdict=Feedbacktabel.objects.all()
    return render(request,'viewFeedbacktabel.html',{'userdict':userdict})

def insertDrivertabel(request):
    if request.method == "POST":
        s1 = request.POST.get('t1')
        s2 = request.POST.get('t2')
        s3 = request.POST.get('t3')
        s4 = request.POST.get('t4')
        s5 = request.POST.get('t5')
        s6 = request.POST.get('t6')
        s7 = request.POST.get('t7')
        Drivertabel.objects.create(driver_id=s1, name=s2, license_number=s3, phone=s4,email=s5,assigned_bus_id=s6,status=s7)
        p = Drivertabel.objects.all().order_by('id').last()
        pid = int(p.driver_id) + 1
        return render(request,"Drivertableiinfo.html",{'pid':pid})
    p = Drivertabel.objects.all().order_by('id').last()
    pid = int(p.driver_id) + 1
    return render(request, "Drivertableiinfo.html",{'pid':pid})

def showDrivertabel(request):
    userdict=Drivertabel.objects.all()
    return render(request,"viewDrivertabel.html",{'userdict':userdict})

def drivertabel_del(request,pk):
    id=Drivertabel.objects.get(id=pk)
    id.delete()
    userdict=Drivertabel.objects.all()
    return render(request,'viewDrivertabel.html',{'userdict':userdict})


def insertBusmaintenance(request):
    if request.method == "POST":
        s1 = request.POST.get('t1')
        s2 = request.POST.get('t2')
        s3 = request.POST.get('t3')
        s4 = request.POST.get('t4')
        s5 = request.POST.get('t5')
        s6 = request.POST.get('t6')
        Busmaintenance.objects.create(maintenance_id=s1, bus_id=s2,maintenance_type=s3, service_date=s4,next_date=s5,status=s6)
        p = Busmaintenance.objects.all().order_by('id').last()
        pid = int(p.maintenance_id) + 1
        return render(request,"Busmaintenanceinfo.html",{'pid':pid})
    p = Busmaintenance.objects.all().order_by('id').last()
    pid = int(p.maintenance_id) + 1
    return render(request, "Busmaintenanceinfo.html",{'pid':pid})

def showBusmaintenance(request):
    userdict=Busmaintenance.objects.all()
    return render(request,"viewBusmaintenance.html",{'userdict':userdict})

def busmaintenance_del(request,pk):
    id=Busmaintenance.objects.get(id=pk)
    id.delete()
    userdict=Busmaintenance.objects.all()
    return render(request,'viewBusmaintenance.html',{'userdict':userdict})



def insertTrafficcontrol(request):
    if request.method == "POST":
        s1 = request.POST.get('t1')
        s2 = request.POST.get('t2')
        s3 = request.POST.get('t3')
        s4 = request.POST.get('t4')
        Trafficcontrol.objects.create(tracking_id=s1,bus_id=s2,current_locatione=s3,sppeed=s4)
        p = Trafficcontrol.objects.all().order_by('id').last()
        pid = int(p.tracking_id) + 1
        return render(request,"Trafficcontrolinfo.html",{'pid':pid})
    p = Trafficcontrol.objects.all().order_by('id').last()
    pid = int(p.tracking_id) + 1
    return render(request, "Trafficcontrolinfo.html",{'pid':pid})

def showTrafficcontrol(request):
    userdict=Trafficcontrol.objects.all()
    return render(request,"viewTrafficcontrol.html",{'userdict':userdict})

def trafficcontrol_del(request,pk):
    id=Trafficcontrol.objects.get(id=pk)
    id.delete()
    userdict=Trafficcontrol.objects.all()
    return render(request,'viewTrafficcontrol.html',{'userdict':userdict})




def insertPassdetabel(request):
    uname = request.session['username']
    if request.method == "POST":
        s1 = request.POST.get('t1')
        s2 = request.POST.get('t2')
        s3 = request.POST.get('t3')
        s4 = request.POST.get('t4')
        s5 = request.POST.get('t5')
        s6 = request.POST.get('t6')
        s7 = request.POST.get('t7')
        Passtabel.objects.create(pass_id=s1, user_id=s2,pass_type=s3, start_date=s4,end_date=s5,amount=s6,status=s7)
        return render(request, 'qr.html')
    p = Passtabel.objects.all().order_by('id').last()
    pid = int(p.pass_id) + 1
    return render(request, "Passdetailsinfo.html",{'pid':pid, 'uname':uname})

def showPasstabel(request):
    userdict=Passtabel.objects.all()
    return render(request,"viewPasstabel.html",{'userdict':userdict})

def passtable_del(request,pk):
    id=Passtabel.objects.get(id=pk)
    id.delete()
    userdict=Passtabel.objects.all()
    return render(request,'viewPasstabel.html',{'userdict':userdict})


def sendmail(request):
    if request.method == "POST":
        email = request.POST.get('t1')
        user = userlogin.objects.get(username=email)
        password = user.password

        mail = smtplib.SMTP('smtp.gmail.com', 587)
        mail.ehlo()
        mail.starttls()
        mail.login('sathvikam1125@gmail.com', 'cmau vzey avlp cqqx')
        mail.sendmail('sathvikam1125@gmail.com',email, password)
        mail.close()
        return render(request, 'forgotpassword.html')
    return render(request, 'forgotpassword.html')

def add_schedule(request, route_id):
    if request.method == 'POST':
        schedule_id = request.POST['t1']
        bus_id = request.POST['t2']
        route_id = request.POST['t3']
        arrival_time = request.POST['t4']
        departure_time = request.POST['t5']

        bus_schedule.objects.create(
            schedule_id=schedule_id,
            bus_id=bus_id,
            route_id=route_id,
            arrival_time=arrival_time,
            departure_time=departure_time
        )
        return redirect('showRoutetable')  # Redirect after success
    p = bus_schedule.objects.all().order_by('id').last()
    pid = int(p.schedule_id) + 1
    return render(request, 'add_schedule.html', {'pid': pid, 'route_id': route_id})

def view_routes(request):
    userdict = Routetable.objects.all()
    return render(request, 'view_routes.html', {'userdict': userdict})


def view_busschedule(request):
    data = bus_schedule.objects.all()
    return render(request, 'view_busschedule.html', {"userdict": data})

# Add ticket with selected bus_id
def add_ticket(request, bus_id):
    uname = request.session['username']
    if request.method == "POST":
        ticket_id = request.POST['t1']
        user_id = request.POST['t2']
        stopfrom = request.POST['t4']
        stopto = request.POST['t5']
        payment_status = request.POST['t6']

        ticket = ticketstabel(
            ticket_id=ticket_id,
            user_id=user_id,
            stop_id=bus_id,
            stopfrom=stopfrom,
            stopto=stopto,
            payment_status=payment_status
        )
        ticket.save()
        return redirect('insertPaymenttabel')  # Redirect to schedule after submission
    p = ticketstabel.objects.all().order_by('id').last()
    pid = int(p.ticket_id) + 1
    return render(request, 'add_ticket.html', {'pid': pid,'uname':uname, 'bus_id': bus_id})

def citizenadd_ticket(request, bus_id):
    uname = request.session['username']
    if request.method == "POST":
        ticket_id = request.POST['t1']
        user_id = request.POST['t2']
        stopfrom = request.POST['t4']
        stopto = request.POST['t5']
        payment_status = request.POST['t6']

        ticket = ticketstabel(
            ticket_id=ticket_id,
            user_id=user_id,
            stop_id=bus_id,
            stopfrom=stopfrom,
            stopto=stopto,
            payment_status=payment_status
        )
        ticket.save()
        return render(request, 'qr.html') # Redirect to schedule after submission
    p = ticketstabel.objects.all().order_by('id').last()
    pid = int(p.ticket_id) +1
    return render(request, 'citizenadd_ticket.html', {'pid': pid,'uname':uname, 'bus_id': bus_id})

def qr(request):
    return render(request, 'qr.html')