from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Video(models.Model):
    url = models.URLField(max_length=500, null=True, blank=True)
    video_file = models.FileField(upload_to="videos/", null=True, blank=True)
    title = models.CharField(max_length=200, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name="videos")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title or self.url or (self.video_file.name if self.video_file else "Untitled")

    @property
    def source_url(self):
        """Return whichever source is available — link or uploaded file."""
        if self.url:
            return self.url
        if self.video_file:
            return self.video_file.url
        return ""