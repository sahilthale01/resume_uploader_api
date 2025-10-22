from django.db import models
# Create your models here.  

gender_choices = (
    ("M", "Male"),
    ("F", "Female"),
    ("O", "Other")
)

class Profile(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    dob = models.DateField(auto_now=False, auto_now_add=False)
    state = models.CharField(max_length=100)
    gender = models.CharField(choices=gender_choices, max_length=10)
    location = models.CharField(max_length=500)
    resume = models.FileField(upload_to="files", blank=False)

    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['-id']  # Newest profiles appear first
    