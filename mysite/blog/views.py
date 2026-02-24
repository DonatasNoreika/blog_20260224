from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import render, reverse
from django.urls import reverse_lazy
from django.views import generic
from .models import Post

def posts(request):
    posts = Post.objects.all().order_by("-pk")
    context = {
        "posts": posts,
    }
    return render(request, template_name="posts.html", context=context)

def post(request, post_pk):
    return render(request, template_name="post.html", context={"post": Post.objects.get(pk=post_pk)})

@login_required
def user_posts(request):
    posts = Post.objects.filter(user=request.user).order_by("-pk")
    context = {
        "posts": posts,
    }
    return render(request, template_name="posts.html", context=context)


class PostCreateView(LoginRequiredMixin, generic.CreateView):
    model = Post
    fields = ['title', 'content']
    success_url = reverse_lazy('posts')
    template_name = "post_form.html"

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.save()
        return super().form_valid(form)


class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, generic.UpdateView):
    model = Post
    fields = ['title', 'content']
    template_name = "post_form.html"
    # success_url = reverse_lazy('posts')

    def get_success_url(self):
        return reverse("post", kwargs={'pk': self.object.pk})

    def test_func(self):
        return self.get_object().user == self.request.user


class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, generic.DeleteView):
    model = Post
    context_object_name = 'post'
    success_url = reverse_lazy('posts')
    template_name = "post_delete.html"

    def test_func(self):
        return self.get_object().user == self.request.user