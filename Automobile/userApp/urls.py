from django.urls import path, re_path
from userApp import views as vws


urlpatterns=[
    re_path(r'^profile/(?P<userId>\d+)/', vws.display_profile, name="profile"),
    re_path(r'^edit_profile/(?P<userId>\d+)/', vws.edit_profile, name="edit_profile"),
    re_path(r'^deactivate_profile/(?P<userId>\d+)/', vws.deactivate_profile, name="deactivate_profile"),
    re_path(r'^all_users/(?P<status>\w+)/', vws.display_users, name="all_users"),
    re_path(r'^delete_profile/(?P<userId>\d+)/', vws.delete_profile, name="delete_profile"),



    
    

    
]