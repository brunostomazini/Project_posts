from django.db import models 

class Post(models.Model):
    text = models.TextField()

    def __str__(self):
        return f'Id:{self.id} - {self.text[:50]}'
    