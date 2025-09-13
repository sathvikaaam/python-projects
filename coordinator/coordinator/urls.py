"""
URL configuration for coordinator project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from customer import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('logcheck', views.logcheck, name='logcheck'),
    path('showlogin',views.showlogin,name='showlogin'),
    path('',views.showindex,name='showindex'),
    path('changepassword', views.changepassword, name='changepassword'),

    path('insertuserreg', views.insertuserreg, name='insertuserreg'),
    path('insertBustable',views.insertBustable,name='insertBustable'),
    path('insertRoutetable', views.insertRoutetable, name='insertRoutetable'),
    path('insertbus_schedule', views.insertbus_schedule, name='insertbus_schedule'),
    path('insertTickettabel', views.insertTickettabel, name='insertTickettabel'),
    path('insertPaymenttabel', views.insertPaymenttabel, name='insertPaymenttabel'),
    path('insertFeedbacktabel', views.insertFeedbacktabel, name='insertFeedbacktabel'),
    path('insertDrivertabel', views.insertDrivertabel, name='insertDrivertabel'),
    path('insertBusmaintenance', views.insertBusmaintenance, name='insertBusmaintenance'),
    path('insertTrafficcontrol', views.insertTrafficcontrol, name='insertTrafficcontrol'),
    path('insertPassdetabel', views.insertPassdetabel, name='insertPassdetabel'),
    path('sendmail',views.sendmail,name='sendmail'),

    #view

    path('showuserreg',views.showuserreg,name='showuserreg'),
    path('showBustable',views.showBustable,name='showBustable'),
    path('showRoutetable',views.showRoutetable,name='showRoutetable'),
    path('showbus_schedule', views.showbus_schedule, name='showbus_schedule'),
    path('showTickettabel', views.showTickettabel, name='showTickettabel'),
    path('showPaymenttabel',views.showPaymenttabel,name='showPaymenttabel'),
    path('showFeedbacktabel',views.showFeedbacktabel,name='showFeedbacktabel'),
    path('showDrivertabel',views.showDrivertabel,name='showDrivertabel'),
    path('showBusmaintenance', views.showBusmaintenance, name='showBusmaintenance'),
    path('showTrafficcontrol', views.showTrafficcontrol, name='showTrafficcontrol'),
    path('showPasstabel', views.showPasstabel, name='showPasstabel'),
    path('showadmin_home',views.showadmin_home,name='showadmin_home'),
path('showadmin_home',views.showadmin_home,name='showadmin_home'),
path('showadmin_home',views.showadmin_home,name='showadmin_home'),


    # delete urls

    path('userreg_del/(?P<pk>\d+)/$', views.userreg_del, name='userreg_del'),
    path('Bustable_del/(?P<pk>\d+)/$', views.Bustable_del, name='Bustable_del'),
    path('citizenadd_ticket//<str:bus_id>/', views.citizenadd_ticket, name='citizenadd_ticket'),


    path('citisenshowbus_schedule',views.citisenshowbus_schedule,name='citisenshowbus_schedule'),
    path('routetable_del/(?P<pk>\d+)/$', views.routetable_del, name='routetable_del'),
    path('busschedule_del/(?P<pk>\d+)/$', views.busschedule_del, name='busschedule_del'),
    path('tickettabel_del/(?P<pk>\d+)/$', views.tickettabel_del, name='tickettabel_del'),
    path('paymenttabel_del/(?P<pk>\d+)/$', views.paymenttabel_del, name='paymenttabel_del'),
    path('feedbacktabel_del/(?P<pk>\d+)/$', views.feedbacktabel_del, name='feedbacktabel_del'),
    path('drivertabel_del/(?P<pk>\d+)/$', views.drivertabel_del, name='drivertabel_del'),
    path('busmaintenance_del/(?P<pk>\d+)/$', views.busmaintenance_del, name='busmaintenance_del'),
    path('trafficcontrol_del/(?P<pk>\d+)/$', views.trafficcontrol_del, name='trafficcontrol_del'),
    path('passtable_del/(?P<pk>\d+)/$', views.passtable_del, name='passtable_del'),

    path('add_schedule/<str:route_id>/', views.add_schedule, name='add_schedule'),
path('view_routes/', views.view_routes, name='view_routes'),

    path('view_busschedule/', views.view_busschedule, name='view_busschedule'),
    path('add_ticket/<str:bus_id>/', views.add_ticket, name='add_ticket'),
    path('qr',views.qr,name='qr'),
]
