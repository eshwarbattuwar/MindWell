from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.utils.text import slugify


class SignUpForm(UserCreationForm):
    first_name = forms.CharField(required=False)
    last_name = forms.CharField(required=False)
    email = forms.EmailField(required=True, help_text="We'll never share your email.")

    class Meta(UserCreationForm.Meta):
        model = User
        # Username is auto-generated; not exposed on the form
        fields = ("first_name", "last_name", "email", "password1", "password2")

    def save(self, commit: bool = True):
        user = super().save(commit=False)
        user.email = self.cleaned_data.get("email")
        user.first_name = self.cleaned_data.get("first_name", "")
        user.last_name = self.cleaned_data.get("last_name", "")
        # Auto-generate a unique username from name or email prefix
        base = (user.first_name or user.last_name) and f"{user.first_name} {user.last_name}" or (user.email.split("@")[0] if user.email else "user")
        candidate = slugify(base) or "user"
        unique = candidate
        idx = 1
        while User.objects.filter(username=unique).exists():
            idx += 1
            unique = f"{candidate}{idx}"
        user.username = unique
        if commit:
            user.save()
        return user


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ("first_name", "last_name", "email")
        widgets = {
            "first_name": forms.TextInput(attrs={"placeholder": "First name"}),
            "last_name": forms.TextInput(attrs={"placeholder": "Last name"}),
            "email": forms.EmailInput(attrs={"placeholder": "you@example.com"}),
        }

