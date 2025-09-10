from django.urls import path
from .import views



urlpatterns=[
    path('chart/',views.chart),
    path('',views.BooksListView.as_view(),name='listview'),
    path('create-view/',views.BooksCreateView.as_view(),name='create-view'),
    path('detail-view/<int:pk>',views.BooksDetailView.as_view(),name='detail-view'),
    path('update-view/<int:pk>',views.BooksUpdateView.as_view(),name='update-view'),
    path('delete-view/<int:pk>',views.BooksDeleteView.as_view(),name='delete-view'),
    path('index/',views.index),
    path('search/',views.SearchBook,name="search_book"),
    path('register/',views.register,name='register'),
    path('login/',views.logIn,name='login'),
    path('logout/',views.logOut,name='logout'),
    path('home/',views.home, name='home'),
    path('addtocart/<int:book_id>/', views.add_to_cart, name='add-to-cart'),
    path('viewcart/',views.view_cart,name='view-cart'),
    path('increase/<int:item_id>/', views.increase_quantity, name='increase-quantity'),
    path('decrease/<int:item_id>/', views.decrease_quantity, name='decrease=quantity'),
    path('remove/<int:item_id>/', views.remove_from_cart, name='remove-quantity'),



]