from django.db import models
from django.urls import reverse

class TvTitle(models.Model):
    title = models.CharField(max_length=200)
    date = models.CharField(max_length=200)
    photo = models.ImageField(upload_to='static/')
 
    def __str__(self):
        return self.title

    def get_info_list(self):
        return self.tvinfo_set.all()
    
class TvInfo(models.Model):
    title = models.ForeignKey(TvTitle, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    review = models.CharField(max_length=200)
    rating = models.IntegerField(default=5, choices=[(i, str(i)) for i in range(1, 11)])

    def __str__(self):
        return self.info
        return self.name
        return self.review
        return self.rating

    def get_absolute_url(self):
        return reverse('titlelist', kwargs={'pk':self.pk})
