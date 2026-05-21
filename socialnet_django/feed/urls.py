from django.urls import path
from . import views

app_name = 'feed'

urlpatterns = [
    path('', views.PostListView.as_view(), name='home'),
    path('home/', views.PostListView.as_view(), name='home_alt'),
    path('post/new/', views.post_create, name='post_create'),
    path('post/<slug:slug>/', views.PostDetailView.as_view(), name='post_detail'),
    path('about/', views.about, name='about'),
    path('gallery/', views.gallery, name='gallery'),
    path('contact/', views.contact, name='contact'),
    path('faq/', views.faq, name='faq'),
    path('termeni/', views.termeni, name='termeni'),
    path('confidentialitate/', views.confidentialitate, name='confidentialitate')
]

