from django.db import models

class Friend(models.Model):
    name = models.CharField(max_length=100)
    about = models.TextField()
    image = models.ImageField(upload_to='friends/', blank=True, null=True)

    def __str__(self):
        return self.name