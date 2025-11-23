from django.db import models

class CareerPath(models.Model):
    Career_Name = models.CharField(max_length=200)
    Domain = models.CharField(max_length=200)

    def __str__(self):
        return self.Career_Name


class Skill(models.Model):
    Skill_Name = models.CharField(max_length=200)
    Domain = models.CharField(max_length=200)
    CareerPaths = models.ManyToManyField(CareerPath, related_name="skills")

    def __str__(self):
        return self.Skill_Name


class Resource(models.Model):
    Resource_Name = models.CharField(max_length=200)
    Resource_Type = models.CharField(max_length=100)
    Link = models.URLField()
    Skill = models.ForeignKey(Skill, on_delete=models.CASCADE, related_name="resources")

    def __str__(self):
        return self.Resource_Name
