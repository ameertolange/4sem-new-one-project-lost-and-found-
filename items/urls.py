from django.urls import path
from . import views

urlpatterns = [
    path('',                    views.home,          name='home'),
    path('lost/',               views.lost_list,     name='lost_list'),
    path('found/',              views.found_list,    name='found_list'),
    path('item/<int:pk>/',      views.item_detail,   name='item_detail'),
    path('report/',             views.report_item,   name='report_item'),
    path('my-items/',           views.my_items,      name='my_items'),
    path('resolve/<int:pk>/',   views.mark_resolved, name='mark_resolved'),
]
