from django.db import models
from django.contrib.auth.models import User,AbstractUser
from django.contrib.auth import login

class Post(models.Model):
    Creature = models.ForeignKey(User, related_name='posts', on_delete=models.CASCADE)
    caption = models.TextField()
    title = models.CharField(max_length=30)
    like = models.ManyToManyField(User, related_name='likes', blank=True)
    creat_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Comment(models.Model):
    post = models.ForeignKey(Post, related_name='comments', on_delete=models.CASCADE) 
    commenter = models.ForeignKey(User, related_name='comments', on_delete=models.CASCADE)
    commenting = models.CharField(max_length=100)
    likes = models.ManyToManyField(User, related_name='likes_comment', blank=True)
    commented_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return 'liked'

class Replies(models.Model):
    comment = models.ForeignKey(Comment, related_name='replies', on_delete=models.CASCADE)  
    author = models.ForeignKey(User, related_name='replies', on_delete=models.CASCADE)  
    content = models.CharField(max_length=50) 
    like = models.ManyToManyField(User, related_name='likes_reply', blank=True)

    def __str__(self):
        return 'reply'

class Follow(models.Model):
    follower = models.ForeignKey(User,related_name='following',on_delete=models.CASCADE)
    following = models.ForeignKey(User,related_name='followers',on_delete=models.CASCADE)
    followed_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.follower.username} followed {self.following.username}"