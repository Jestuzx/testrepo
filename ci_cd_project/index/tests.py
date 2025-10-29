from django.test import TestCase

from .models import Post
# Create your tests here.

class IndexTestCase(TestCase):

    def setUp(self):
        pass


    def tearDown(self):
        pass   

    def test_db(self):
        post = Post.objects.create(title="test post", content='test content')
        self.assertEqual(post.title, "test post")

        