from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.views.generic import ListView, DetailView
from .models import Post 
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .forms import PostForm, RegisterForm

# Create your views here.


class PostListView(LoginRequiredMixin, ListView):
    model = Post
    template_name = 'feed/home.html'
    context_object_name = 'posts'
    paginate_by = 7

    def get_queryset(self):
        queryset = Post.objects.all()

        autor = self.request.GET.get('autor')
        order = self.request.GET.get('order', 'asc')
        sort = self.request.GET.get('sort', 'author')

        if autor:
            queryset = queryset.filter(author_name=autor)

        if sort == 'author':
            if order == 'desc':
                queryset = queryset.order_by('-author_name')
            else:
                queryset = queryset.order_by('author_name')

        elif sort == 'date':
            if order == 'desc':
                queryset = queryset.order_by('-created_at')
            else:
                queryset = queryset.order_by('created_at')

        return queryset
class PostDetailView(LoginRequiredMixin, DetailView): 
    model = Post 
    template_name = 'feed/post_detail.html' 
    context_object_name = 'post'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'   

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        current_post = self.object

        context['previous_post'] = Post.objects.filter(
            pk__lt=current_post.pk
        ).order_by('-pk').first()

        context['next_post'] = Post.objects.filter(
            pk__gt=current_post.pk
        ).order_by('pk').first()

        context['related_posts'] = Post.objects.filter(
            author_name=current_post.author_name
        ).exclude(
            pk=current_post.pk
        )[:3]

        return context 

def about(request):
    return render(request, 'feed/about_us.html')

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():  
            user = form.save()
            login(request, user)
            return redirect('feed:home')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', { 'form': form })

def gallery(request):
    return render(request, 'feed/gallery.html')

def contact(request):
    return render(request, 'feed/contact.html')

def faq(request):
    return render(request, 'feed/faq.html')

def termeni(request):
    return render(request, 'feed/termeni.html')

def confidentialitate(request):
    return render(request, 'feed/confidentialitate.html')

def post_create(request): 
    if request.method == 'POST': 
        form = PostForm(request.POST) 
        if form.is_valid(): 
            post = form.save() 
            return redirect(post.get_absolute_url()) 
    else: 
        form = PostForm() 
    return render(request, 'feed/post_form.html', {'form': form}) 

