from django.db import models

class migration_table(models.Model):
    Cust_name = models.CharField(max_length=2000)
    Mob_no = models.CharField(max_length=200, default="Unknown")




class own_table(models.Model):
    name_agent = models.CharField(max_length=2000)
    last_name = models.CharField(max_length=2000, default="Unknown")  # Set default here

    class Meta:
        db_table = 'own_table'

    def __str__(self):
        return f"{self.name_agent} {self.last_name}"
