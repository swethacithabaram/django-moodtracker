from django.urls import path
from . import views
app_name = 'journalapp' 

# urlpatterns = [
#     path('login', views.login_view, name='login'),
#     path('register/', views.register_view, name='register'),
#     path('logout/', views.logout_view, name='logout'),
#     path('dashboard/', views.dashboard, name='dashboard'),
#     path('add/', views.add_entry, name='add'),

#     path('chart-data/', views.chart_data, name='chart_data'),
#     path('calendar-data/', views.calendar_data, name='calendar_data'),
# ]



from django.urls import path
from . import views

urlpatterns = [
    path('', views.register_view, name='form_register'),
    path('form_login/', views.login_view, name='form_login'),
    path('logout/', views.user_logout, name='logout'),
    path('today_entry/', views.today_view, name='today_entry'),
    path('dashboard/', views.dashboard, name='dashboard'),
]


