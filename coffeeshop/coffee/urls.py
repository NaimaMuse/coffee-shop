from django .urls import path
from . import views
# from .views import stafistView, stafDetailView, satffCreateView, staffUpdateView, staffDeleteView


urlpatterns = [
    path('',views.home,name='index'),
    path('about/',views.about,name='about'),
    path('service/',views.service,name='service'),
    path('icecoffee/',views.icecoffee,name='icecoffee'),
    path('contact_us/', views.contact_us, name='contact_us'),
    path('book/', views.book_table, name='book_table'),
    path('booking-success/', views.booking_success, name='booking_success'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('hotcoffee/',views.hot_coffee,name='hotcoffee'),
    # path('booking_list/', views.booking_list, name='booking_list'),
    # path('booking/new/', views.booking_create, name='booking_create'),
    # path('booking/<int:pk>/edit/', views.booking_update, name='booking_update'),
    # path('booking/<int:pk>/delete/', views.booking_delete, name='booking_delete'),
    

    #  path('', views.coffee_list, name='coffee_list'),
    # path('coffee/create/', views.coffee_create, name='coffee_create'),
    # path('coffee/edit/<int:coffee_id>/', views.coffee_update, name='coffee_update'),
    # path('coffee/delete/<int:coffee_id>/', views.coffee_delete, name='coffee_delete'),
    # path('order/<int:coffee_id>/', views.order_create, name='order_create'),
    # path('orders/', views.order_list, name='order_list'),
    # path('order/edit/<int:order_id>/', views.order_update, name='order_update'),
    # path('order/delete/<int:order_id>/', views.order_delete, name='order_delete'),

    # path('staf-list/', stafistView.as_view(), name='staf-list'),
    # path('staff/<int:pk>/', stafDetailView.as_view(), name='staf-detail'),
    # path('staff/new/', stafDetailView.as_view(), name='satffCreateView'),
    # path('staff/<int:pk>/edit/', staffUpdateView.as_view(), name='staff-update'),
    # path('staff/<int:pk>/delete/', staffDeleteView.as_view(), name='staff-delete'),


]