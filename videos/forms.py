from django import forms
from .models import Video, Category


class VideoForm(forms.ModelForm):
    new_category = forms.CharField(required=False, max_length=50, label="Or add new category",
                                    widget=forms.TextInput(attrs={"placeholder": "e.g. Mobility"}))

    class Meta:
        model = Video
        fields = ["url", "video_file", "title", "category"]
        widgets = {
            "url": forms.URLInput(attrs={"placeholder": "Paste Instagram / YouTube link"}),
            "title": forms.TextInput(attrs={"placeholder": "Short note (optional)"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["category"].required = False
        self.fields["category"].empty_label = "Select a category"
        self.fields["url"].required = False
        self.fields["video_file"].required = False

    def clean(self):
        cleaned_data = super().clean()
        category = cleaned_data.get("category")
        new_cat = (cleaned_data.get("new_category") or "").strip()
        if not category and not new_cat:
            raise forms.ValidationError("Pick an existing category or type a new one below.")

        url = cleaned_data.get("url")
        video_file = cleaned_data.get("video_file")
        if not url and not video_file:
            raise forms.ValidationError("Paste a video link or upload a video file.")
        if url and video_file:
            raise forms.ValidationError("Use either a link or an upload, not both.")
        return cleaned_data

    def save(self, commit=True):
        instance = super().save(commit=False)
        new_cat = (self.cleaned_data.get("new_category") or "").strip()
        if new_cat:
            category, _ = Category.objects.get_or_create(name=new_cat)
            instance.category = category
        if commit:
            instance.save()
        return instance