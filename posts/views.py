from django.urls import reverse_lazy
from django.views.generic import ListView
from django.views.generic.edit import CreateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import Post
from .forms import PostForm


class PostListView(ListView):
    model = Post
    context_object_name = 'posts'
    template_name = 'posts/post_list.html'
    ordering = ['-created_at']


class PostCreateView(CreateView):
    model = Post
    form_class = PostForm
    template_name = 'posts/crear_post.html'
    success_url = reverse_lazy('feed:feed')  

    def form_valid(self, form):
        form.instance.user = self.request.user 
        return super().form_valid(form)


# ✅ NEW: PostDeleteView
class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    success_url = reverse_lazy('feed:feed')

    def test_func(self):
        # Only allow the user who created the post to delete it
        post = self.get_object()
        return self.request.user == post.user

    def handle_no_permission(self):
        from django.http import HttpResponseForbidden
        return HttpResponseForbidden("You do not have permission to delete this post.")
