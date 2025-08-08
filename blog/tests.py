from django.test import TestCase
from django.urls import reverse
from .models import Post, Comment
from django.contrib.auth.models import User

class PostModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.post = Post.objects.create(title='Test Post', content='This is a test post.', author=self.user)

    def test_post_creation(self):
        self.assertEqual(self.post.title, 'Test Post')
        self.assertEqual(self.post.content, 'This is a test post.')
        self.assertEqual(self.post.author.username, 'testuser')

class PostViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.post = Post.objects.create(title='Test Post', content='This is a test post.', author=self.user)

    def test_post_detail_view(self):
        response = self.client.get(reverse('post_detail', args=[self.post.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Post')
        self.assertContains(response, 'This is a test post.')

    def test_post_create_view(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.post(reverse('post_create'), {'title': 'New Post', 'content': 'Content of new post.'})
        self.assertEqual(response.status_code, 302)  # Redirect after successful creation
        self.assertTrue(Post.objects.filter(title='New Post').exists())

class CommentModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.post = Post.objects.create(title='Test Post', content='This is a test post.', author=self.user)
        self.comment = Comment.objects.create(post=self.post, author=self.user, content='This is a comment.')

    def test_comment_creation(self):
        self.assertEqual(self.comment.content, 'This is a comment.')
        self.assertEqual(self.comment.post.title, 'Test Post')

class CommentViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.post = Post.objects.create(title='Test Post', content='This is a test post.', author=self.user)

    def test_comment_create_view(self):
        self.client.login(username='testuser', password='testpass')
        response = self.client.post(reverse('add_comment', args=[self.post.id]), {'content': 'New comment'})
        self.assertEqual(response.status_code, 302)  # Redirect after successful comment
        self.assertTrue(Comment.objects.filter(content='New comment').exists())