from django.shortcuts import render
from django.views.generic import TemplateView
from django.views.generic.base import RedirectView
from django.views.generic import ListView, DetailView, FormView, CreateView, UpdateView, DeleteView
from .models import Post
from .forms import PostForm
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
# Create your views here.


 #     """
#     function based view to show index page 
#     """
#     return render(request,'index.html')



class IndexView(TemplateView):
    '''
    class based view to show index page 
    '''
    template_name = 'index.html'

    def get_context_data(self,**kwargs):
        context = super().get_context_data(**kwargs)
        context['name'] = 'Reza'
        context['posts'] = Post.objects.all()
        return context



# # Function based view for redirect 
# from django.shortcuts import redirect
# def redirectToMaktab(request):
#     return redirect('https://maktabkhoneh.com ')


class RedirectToMaktab(RedirectView):
    url = 'https://www.maktabkhooneh.com'


class PostListView(PermissionRequiredMixin,LoginRequiredMixin,ListView):
    permission_required = 'blog.view_post'
    # queryset = Post.objects.all() 
    model = Post
    paginate_by = 2 
    context_object_name = 'posts'
    ordering = '-id'

    # def get_queryset(self):
    #     posts = Post.objects.filter(status=True)
    #     return posts


class PostDetailView(LoginRequiredMixin,DetailView):
    # template_name = 'post-detail.html'
    model = Post


# class PostCreateView(FormView):
#     template_name = 'contact.html'
#     form_class = PostForm
#     success_url = '/blog/post'

#     def form_valid(self,form):
#         form.save()
#         return super().form_valid(form)


class PostCreateView(LoginRequiredMixin,CreateView):
    model = Post 
    # fields = ['author','title','content','status','category','published_date']
    form_class = PostForm
    success_url = '/blog/post'


    def form_valid(self,form):
        form.instance.author = self.request.user
        return super().form_valid(form)



class PostEditView(LoginRequiredMixin,UpdateView):
    model = Post
    form_class = PostForm
    success_url = '/blog/post/'


class PostDeleteView(LoginRequiredMixin,DeleteView):
    model = Post
    success_url = '/blog/post'
