from django.shortcuts import render,redirect
from django.http import HttpResponse
from App.models import *
from django.db.models import Sum
from django.utils import timezone
from datetime import timedelta
from django.contrib import messages
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

# Create your views here.

def AdminLogin(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        Admin = User.objects.filter(username=username)

        if not Admin.exists():
            messages.error(request, f'"{username}" is not Registed as authorize to access this pages** ')
        else:
            Admin = authenticate(request, username=username, password=password)
            if Admin is not None and Admin.is_superuser:
                login(request, Admin)
                return redirect('dashboard')
            
            else:
                messages.error(request, 'Invalid username or password')

    return render(request, 'main/AdminLogin.html')

@login_required(login_url='adminlogin')
def AdminLogOut(request):
    logout(request) 
    return redirect('adminlogin')

@login_required(login_url='adminlogin')
def ChangePassword(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)  # Important!
            messages.success(request, 'Your password was successfully changed!')
            return redirect('adminProfile')
        else:
            messages.error(request, 'User Password and username is name Please Enter Strong Password userning Bellow Guidelines')
    else:
        form = PasswordChangeForm(request.user)
    
    context={
        'form':form
    }
    return render(request, 'AccountProfile/ChangePassword.html',context)


@login_required(login_url='adminlogin')
def Home(request):
    today = timezone.now().date()
    ordered_notifations = Order.objects.filter(order_date__date=today)
    recent_comment = Comment.objects.filter(Commented_at__date = today)

    context ={
        'newComment':recent_comment,
        'newOrder':ordered_notifations
        
    }
    return render(request, 'partials/Nav-pannel.html',context)

@login_required(login_url='adminlogin')
def Dashboard(request):
    Categorys = Category.objects.all().order_by('-id')
    today = timezone.now().date()

    ordered_notifations = Order.objects.filter(order_date__date=today)

    total_revenue = PaidOrder.objects.aggregate(
    revenue=Sum('total_price'))['revenue'] or 0
    total_sale = PaidOrder.objects.aggregate(total_quantity=Sum('quantity'))['total_quantity'] or 0
    today_orders = PaidOrder.objects.filter(completed_at__date=today)
    today_revenue = today_orders.aggregate(total=Sum('total_price'))['total'] or 0
    tts = today_orders.aggregate(ts=Sum('quantity'))['ts'] or 0
    
    recent_orders = Order.objects.filter(order_date__date= today)

    sold_product = PaidOrder.objects.all()
    data =[
        {'name':p.product_name, 'quantity':p.quantity,}
        for p in sold_product
    ]



    context = {
        'categorys':Categorys,
        'total_revenue':total_revenue,
        'today_revenue': today_revenue,
        'total_sale':total_sale,
        'tts':tts,
        'recent_order':recent_orders,
        'newOrder':ordered_notifations,
        'sold_data':data
       

    }
    return render(request, 'main/dashboard.html',context)


@login_required(login_url='adminlogin')
def AdminOrder(request):

    today = timezone.now().date()
    ordered_notifations = Order.objects.filter(order_date__date=today)
    recent_comment = Comment.objects.filter(Commented_at__date = today)
    
    view_Orders = Order.objects.all().order_by("-id")
    context = {
        'VO':view_Orders,
        'newOrder':ordered_notifations,
        'recent_comment':recent_comment
    }

    return render(request, 'main/Admin_order.html',context)

@login_required(login_url='adminlogin')
def OrderViewDetails(request,id):

    today = timezone.now().date()
    ordered_notifations = Order.objects.filter(order_date__date=today)
    recent_comment = Comment.objects.filter(Commented_at__date = today)

    detail_order = Order.objects.get(id=id)
    
    __Order = dict()

    if request.method == 'POST':
        detail_order = Order.objects.get(id=id)

        detail_order.status = request.POST.get('status')
        detail_order.save()
            

    context ={
        'detailOrder':detail_order,
        'newOrder':ordered_notifations,
        'recent_comment':recent_comment
    }
    return render(request, 'main/orderViewDetail.html', context)

@login_required(login_url='adminlogin')
def DeleteProducts(request, id):

    deleteOrders = Order.objects.get(id=id)
    deleteOrders.delete()
    messages.info(request, 'Ordered Product Is Successfully Deleted..')
    return redirect('admin_orders')

@login_required(login_url='adminlogin')
def CompletedOrders(request):
    today = timezone.now().date()
    ordered_notifations = Order.objects.filter(order_date__date=today)
    recent_comment = Comment.objects.filter(Commented_at__date = today)

    Completed_Orders = PaidOrder.objects.all().order_by("-id")
    context ={
        'completed_orders':Completed_Orders,
        'newOrder':ordered_notifations,
        'recent_comment':recent_comment
    }
    return render(request, 'main/CompletedOrders.html',context)


@login_required(login_url='adminlogin')
def DeleteCompletedOrders(reqeust, id):
    delCompleateOrders= PaidOrder.objects.get(id=id)
    delCompleateOrders.delete()
    messages.info(reqeust, 'Deleted Successfully')
    return redirect('completedOrders')

@login_required(login_url='adminlogin')
def Category_Views(request):

    today = timezone.now().date()
    ordered_notifations = Order.objects.filter(order_date__date=today)
    recent_comment = Comment.objects.filter(Commented_at__date = today)

    getCategory = Category.objects.all().order_by('-id')
    context = {
        'getCategory':getCategory,
        'newOrder':ordered_notifations,
        'recent_comment':recent_comment
    }
    return render(request, 'main/CategoryViews.html',context)

@login_required(login_url='adminlogin')
def AddCategory(request):
    today = timezone.now().date()
    ordered_notifations = Order.objects.filter(order_date__date=today)
    recent_comment = Comment.objects.filter(Commented_at__date = today)

    if request.method == "POST" and request.FILES:
        categoryTitle = request.POST['category-title']
        categorySlug = request.POST['slug']
        categoryImages = request.FILES.get('images')

        add_Category = Category(category_title = categoryTitle, slug=categorySlug, category_images=categoryImages)
        add_Category.save()
        messages.info(request, 'New Category is Added Successfully !!')
        return redirect('categoryViews')
    

    return render(request, 'main/AddCategory.html')

@login_required(login_url='adminlogin')
def DelCat(request,id):
    getCat = Category.objects.get(id=id)
    getCat.delete()
    messages.info(request, 'Category is Deleted Successfully!!')
    return redirect('categoryViews')


@login_required(login_url='adminlogin')
def UpdateCat(request,id):
    
    today = timezone.now().date()
    ordered_notifations = Order.objects.filter(order_date__date=today)
    recent_comment = Comment.objects.filter(Commented_at__date = today)

    if request.method == 'POST' and request.FILES:
        updateCategory= Category.objects.get(id=id)
        category_title = request.POST['category-title']
        slug = request.POST['slug']
        category_images = request.FILES['images']

        if not category_images:
            updateCategory= Category.objects.get(id=id)
            updateCategory.category_title =category_title
            updateCategory.slug = slug
            updateCategory.category_images = updateCategory.category_images
            updateCategory.save()
            messages.info(request, 'Category is Succecssfuly Updated')
            return redirect('categoryViews')
        else:
            updateCategory= Category.objects.get(id=id)
            updateCategory.category_title =category_title
            updateCategory.slug = slug
            updateCategory.category_images = category_images
            updateCategory.save()
            messages.info(request, 'Category is Succecssfuly Updated')
            return redirect('categoryViews')
    
    updateCategory= Category.objects.get(id=id)

    context = {
        'updateCategory':updateCategory,
        'newOrder':ordered_notifations,
        'recent_comment':recent_comment
    }

    return render(request, 'main/updateCategory.html',context)

def delete_select_category(request):
    if request.method == 'POST':
        selected_ids = request.POST.getlist('selected_ids')
        Category.objects.filter(id__in=selected_ids).delete()
    return redirect('categoryViews')

def detele_complete_order(request):
    if request.method == 'POST':
        selected_ids = request.POST.getlist('selected_ids')
        PaidOrder.objects.filter(id__in=selected_ids).delete()
    return redirect('completedOrders')

def detele_customer_order(request):
    if request.method == 'POST':
        selected_ids = request.POST.getlist('selected_ids')
        Order.objects.filter(id__in=selected_ids).delete()
    return redirect('admin_orders')

def delete_all_comment(request):
    if request.method == 'POST':
        selected_ids = request.POST.getlist('selected_ids')
        Comment.objects.filter(id__in=selected_ids).delete()
    return redirect('Comments')


class MainProducts():
    @login_required(login_url='adminlogin')
    def AddNewProduct(request):
        if request.method == "POST" and request.FILES:
            product_name = request.POST['productName']
            slug = request.POST['slug']
            selling_price = request.POST['selling-price']
            stockCount = request.POST['stockcount']
            description = request.POST['description']
            category_title = request.POST['SelectedCategorys']
            
            try:
                product_category = Category.objects.get(category_title=category_title)
            except Category.DoesNotExist:
                # Handle missing category error
                return HttpResponse("Category not found", status=400)

            product_images = request.FILES['images']

            
            try:
                new_product = Product.objects.create(
                    product_name=product_name,
                    slug=slug,
                    selling_price=selling_price,
                    totalStock = stockCount,
                    descriptions=description,
                    category=product_category,
                    product_images=product_images,
                )
                new_product.save()
                return redirect('productPages')
            except:
                messages.error(request,'This Slug Name is already exist in the system')



        allCat=Category.objects.all()
        context={
            'showCat':allCat
        }
        return render(request, 'main/AddNewproduct.html',context)
    
    @login_required(login_url='adminlogin')
    def productPages(reqeust):
        today = timezone.now().date()
        ordered_notifations = Order.objects.filter(order_date__date=today)
        recent_comment = Comment.objects.filter(Commented_at__date = today)

        showProducts = Product.objects.all().order_by('-id')
        context ={
            'showProducts':showProducts,
            'newOrder':ordered_notifations,
            'recent_comment':recent_comment
        }
        return render(reqeust, 'main/ProductsPages.html', context)
    
    @login_required(login_url='adminlogin')
    def UpdateProducts(request, id):
        if request.method == 'POST':
            get_Prod = Product.objects.get(id=id)

            get_Prod.product_name = request.POST['product_title']
            get_Prod.slug = request.POST['slug']
            get_Prod.totalStock = request.POST['stock']
            get_Prod.descriptions = request.POST['descriptions']
            category = request.POST['select-Cat']

            try:
                get_Prod.category = Category.objects.get(category_title=category)
            except Category.DoesNotExist:
                # Handle missing category error
                return HttpResponse("Category not found", status=400)

            # Handle image field
            uploaded_image = request.FILES.get('images')

            if uploaded_image:
                get_Prod.product_images = uploaded_image
            elif not get_Prod.product_images:
                get_Prod.product_images = get_Prod.product_images

            get_Prod.save()
            messages.success(request, 'Product updated successfully.')
            return redirect('productPages')  # replace with your actual view name

            
        today = timezone.now().date()
        ordered_notifations = Order.objects.filter(order_date__date=today)
        recent_comment = Comment.objects.filter(Commented_at__date = today)  
        getCat = Category.objects.all()  

        get_Prod = Product.objects.get(id=id)
        context ={
            'get_Prod':get_Prod,
            'newOrder':ordered_notifations,
            'recent_comment':recent_comment,
            'GetCat':getCat
        }
        return render(request, 'main/UpdateProducts.html',context)

    @login_required(login_url='adminlogin')
    def DeleteProductsPages(request, id):
        getProd = Product.objects.get(id=id)
        getProd.delete()
        messages.info(request, f'Product "{getProd.product_name}" Deleted Successfuly')
        return redirect('productPages')


class Comments():
    @login_required(login_url='adminlogin')
    def CustomerComments(request):
        get_comments = Comment.objects.all().order_by('-id')
        context = {
            'getComments':get_comments
        }
        return render(request, 'main/Comments.html',context)
    @login_required(login_url='adminlogin')
    def DeleteComments(request, id):
        SelectComments = Comment.objects.get(id=id)
        SelectComments.delete()
        messages.success(request, 'Comments Deletes Successfully!')
        return redirect('Comments')

class AccountProfile():
    @login_required(login_url='adminlogin')
    def accountProfile(request):
        return render(request, 'AccountProfile/accountProfile.html')

class AboutSections():
    def AboutPages(request):
        getAbout =About.objects.all()
        
        context={
            'getAbout':getAbout
        }
        return render(request, 'main/ViewCustomeAbout.html', context)
    
    def CustomeAbout(request):
        if request.method == 'POST' and request.FILES:
            descriptions = request.POST['descriptions']
            images = request.FILES['images']
            upload = About.objects.create(Descriptions = descriptions, Images=images)
            upload.save()
            messages.success(request, 'About Sections is Added into your website')
            return redirect('viewAbout')
        return render(request, 'main/CustomeAbout.html')

    def DeleteAbout(request, id):
        GetAbout = About.objects.get(id=id)
        GetAbout.delete()
        messages.success(request, 'About Pages Deleted Successfully!')
        return redirect('viewAbout')
    
    def UpdateAbout(request, id):
        if request.method == 'POST':
            updateAbout = About.objects.get(id=id)
            updateAbout.Descriptions = request.POST['descriptions']

            uploadedImages = request.FILES.get('images')
            if uploadedImages:
                updateAbout.Images = uploadedImages
            elif not uploadedImages:
                updateAbout.Images = updateAbout.Images
            updateAbout.save()
            return redirect('viewAbout')
        

        updateAbout = About.objects.get(id=id)
        context={
            'updateAbouts':updateAbout
        }
        return render(request, 'main/updateAbout.html',context)