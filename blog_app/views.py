from django.shortcuts import redirect, render
from blog_app.forms import PostForm
from blog_app.models import Post
from django.views.generic import ListView, CreateView, UpdateView, View
from django.views.generic import DetailView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy  # Changed: Use reverse_lazy consistently
from django.utils import timezone

class PostListView(ListView):  # Fixed typo in class name (Listview → ListView)
    model = Post
    template_name = "post_list.html"
    context_object_name = "posts"

    def get_queryset(self):
        posts = Post.objects.filter(published_at__isnull=False).order_by("-published_at")
        return posts

class PostDetailsView(DetailView):
    model = Post
    template_name = "post_detail.html"
    context_object_name = "post"

    def get_queryset(self):
        queryset = Post.objects.filter(pk=self.kwargs["pk"], published_at__isnull=False)
        return queryset
    




class DraftListView(LoginRequiredMixin, ListView):
    model = Post
    template_name = "draft_list.html"
    context_object_name = "posts"

    def get_queryset(self):
        queryset = Post.objects.filter(published_at__isnull=True, author=self.request.user)
        return queryset





class DraftDetailView(LoginRequiredMixin, DetailView):  # Fixed typo in class name (Deatail → Detail)
    model = Post
    template_name = 'draft_detail.html'
    context_object_name = "post"

    def get_queryset(self):
        queryset = Post.objects.filter(pk=self.kwargs["pk"], published_at__isnull=True)
        return queryset




class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    template_name = 'post_create.html'
    form_class = PostForm

    def form_valid(self, form):
        form.instance.author = self.request.user #it used for set author of post
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy("draft-detail", kwargs={'pk': self.object.pk})  # Changed to reverse_lazy





class PostUpdateView(LoginRequiredMixin, UpdateView):
    model = Post
    template_name = "post_create.html"  
    form_class = PostForm  # Fixed form_name → form_class

    def get_success_url(self):
        post = self.get_object()
        if post.published_at:
            return reverse_lazy("post-detail", kwargs={"pk": post.pk})
        else:
            return reverse_lazy("draft-detail", kwargs={'pk': post.pk})


class DraftPublishedView(LoginRequiredMixin, View):
    def get(self, request, pk):
        post = Post.objects.get(pk=pk, published_at__isnull=True)
        post.published_at = timezone.now()
        post.save()
        return redirect("post-list")
        

class PostDeleteView(LoginRequiredMixin, View): 
    def get(self, request, pk):
        post = Post.objects.get(pk=pk)
        post.delete()
        return redirect("post-list")



