from django.contrib import messages, auth
from django.contrib.auth.models import User
from django.db.models import Q
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, DeleteView, UpdateView

from .models import Book, Cart, CartItem
from django.contrib.auth.decorators import login_required


# Create your views here.

def chart(request):
    return render(request,'chart.html')

class  BooksCreateView(CreateView):
    model=Book
    template_name='books.html'
    fields = ['title','price']
    success_url=reverse_lazy('listview')

class BooksListView(ListView):
    paginate_by= 3
    model=Book
    template_name='listview.html'
    context_object_name='books'

class BooksDetailView(DetailView):
    model=Book
    template_name = 'detail.html'
    context_object_name='book'
class BooksUpdateView(UpdateView):
    model=Book
    template_name='update.html'
    fields=['title','price']
    success_url = reverse_lazy('listview')

class BooksDeleteView(DeleteView):
    model=Book
    template_name='delete.html'
    context_object_name='book'
    success_url=reverse_lazy('listview')


def index(request):
    return render(request,'index.html')

def SearchBook(request):
    query = request.GET.get('q')  # returns None if 'q' not present
    books = []

    if query:
        books = Book.objects.filter(Q(title__icontains=query))

    context = {'books': books, 'query': query}
    return render(request, 'search.html', context)

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.info(request, 'Username already exists')
            return redirect('register')

        user = User.objects.create_user(username=username, password=password)
        user.save()
        messages.success(request, 'Account created successfully')
        return redirect('login')

    return render(request, 'register.html')

def logIn(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        email=request.POST.get('email')
        user=auth.authenticate(username=username,password=password,email=email)

        if user is not None:
            auth.login(request,user)
            return redirect('home')
        else:
            messages.info(request,'username or password is incorrect')
            return redirect('login')
    return render(request,'login.html')
def logOut(request):
    auth.logout(request)
    return redirect('login')
def home(request):
    return render(request,'home.html')


@login_required
def add_to_cart(request,book_id):
    book=Book.objects.get(id=book_id)
    if book.Quantity>0:
        cart,create=Cart.objects.get_or_create(user=request.user)
        cart_item,item_created=CartItem.objects.get_or_create(cart=cart,book=book)
        if not item_created:
            cart_item.quantity+=1
            cart_item.save()
    return redirect('view-cart')


def view_cart(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_items = CartItem.objects.filter(cart=cart)

    total_price = sum(item.book.price * item.quantity for item in cart_items)
    total_items = sum(item.quantity for item in cart_items)

    context = {
        'cart_items': cart_items,
        'total_price': total_price,
        'total_items': total_items
    }

    return render(request, 'cart.html', context)
def increase_quantity(request,item_id):
    cart_item=CartItem.objects.get(id=item_id)
    if cart_item<cart_item.quantity:
        cart_item.quantity+=1
        cart_item.save()
    return redirect('view-cart')
def decrease_quantity(request,item_id):
    cart_item=CartItem.objects.get(id=item_id)
    if cart_item.quantity>0:
        cart_item.quantity-=1
        cart_item.save()
    return redirect('view-cart')

def remove_from_cart(request,item_id):
    try:
        cart_item=CartItem.objects.get(id=item_id)
        cart_item.delete()
    except cart_item.DoesNotExist:
        pass
    return redirect('view-cart')













