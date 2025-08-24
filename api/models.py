from django.db import models
class Task(models.Model):
    title = models.CharField(max_length=100)
    description=models.TextField(blank=True, null=True)
    completed = models.BooleanField(default=False)
    class Meta:
        db_table = "api_task"# plural name