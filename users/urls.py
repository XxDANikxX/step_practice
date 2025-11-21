from django.urls import path,include
from .views import *

app_name = 'users'

urlpatterns = [
    path('signup/', signup, name='signup'),
    path('signin/', signin, name='signin'),
    path('signout/', signout, name='signout'),
    # path('change_user/', change_user, name='change_user')
    path('virify_code', verify_code, name='verify_code')
]