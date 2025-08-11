from django.urls import path
from .import views

urlpatterns = [
    path('',views.AdminLogin, name='adminlogin'),
    path('logOutUser/',views.AdminLogOut, name='LoginOuts'),
    path('DashBoard/',views.Dashboard, name='dashboard'),
    path('admin_orders/',views.AdminOrder, name='admin_orders'),
    path('orderViewDetail/<int:id>',views.OrderViewDetails, name='order_view_detail'),
    path('deleteOrders/id=<int:id>',views.DeleteProducts, name='deleteOrders'),
    path('CompletedOrders/',views.CompletedOrders, name='completedOrders'),
    path('delete-Compleated-Orders/<int:id>',views.DeleteCompletedOrders, name='comp-del-order'),
    path('CategoryViews/',views.Category_Views, name='categoryViews'),
    path('AddCategory/',views.AddCategory, name='addCategory'),
    path('DeleteCat/<int:id>',views.DelCat,name='delCats'),
    path('UpdateCat/<int:id>',views.UpdateCat, name='updateCat'),
    path('Add-New-Product/',views.MainProducts.AddNewProduct, name='addNewproduct'),
    path('AddedProducts/',views.MainProducts.productPages, name='productPages'),
    path('DelSelectCategory/delete/',views.delete_select_category, name='delSelectCategory'),
    path('UpdateProducts/ProductsID?=?<int:id>',views.MainProducts.UpdateProducts, name='UpdateProductsPages'),
    path('DeleteProducts/<int:id>',views.MainProducts.DeleteProductsPages, name='DelproductPages'),
    path('AccountProfile/',views.AccountProfile.accountProfile, name='adminProfile'),
    path('ChangePassword/',views.ChangePassword, name='ChangePasswords'),
    path('Comments/',views.Comments.CustomerComments, name='Comments'),
    path('deleteComments/<int:id>',views.Comments.DeleteComments, name='deleteComment'),
    path('ViewAboutsPages/',views.AboutSections.AboutPages, name="viewAbout"),
    path('CustomeAbout/',views.AboutSections.CustomeAbout, name="customeAbout"),
    path('deleteAbout/<int:id>',views.AboutSections.DeleteAbout, name='deleteAbout'),
    path('UpdateAbout/<int:id>',views.AboutSections.UpdateAbout, name='updateAbout'),
    path('deleteCompleteorder/',views.detele_complete_order, name='detele_complete_order'),
    path('detele_customer_order/',views.detele_customer_order, name='delete_customer_order'),
    path('delete_all_comment',views.delete_all_comment, name='delete_all_comment'),

]