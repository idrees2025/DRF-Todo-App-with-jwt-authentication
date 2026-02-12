from django.db import models
from django.conf import settings
# Create your models here...

class Todo(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    name=models.CharField(max_length=222)
    title=models.CharField(max_length=222)
    des=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name