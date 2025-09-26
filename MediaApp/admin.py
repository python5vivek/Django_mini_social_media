from django.contrib import admin
from . import models
# Register your models here.
admin.register(models.Post)
admin.register(models.Comment)
admin.register(models.Follow)
admin.register(models.Replies)
