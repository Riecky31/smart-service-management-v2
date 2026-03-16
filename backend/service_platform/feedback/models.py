from django.db import models
from requests.models import ServiceRequest

class Feedback(models.Model):

 service_request = models.ForeignKey(ServiceRequest,on_delete=models.CASCADE)
 rating = models.IntegerField()
 comments = models.TextField()