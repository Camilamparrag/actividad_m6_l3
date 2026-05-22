from django import forms
from django.core.validators import EmailValidator, MinLengthValidator


class ContactoForm(forms.Form):
    nombre = forms.CharField(
        label="Nombre",
        max_length=50,
        validators=[MinLengthValidator(3, "El nombre debe tener al menos 3 caracteres.")],
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Tu nombre"}),
    )
    email = forms.EmailField(
        label="Email",
        validators=[EmailValidator("Ingrese un correo electrónico válido.")],
        widget=forms.EmailInput(attrs={"class": "form-control", "placeholder": "tu@email.com"}),
    )
    mensaje = forms.CharField(
        label="Mensaje",
        validators=[MinLengthValidator(10, "El mensaje debe tener al menos 10 caracteres.")],
        widget=forms.Textarea(attrs={"class": "form-control", "placeholder": "Escribe tu mensaje aquí...", "rows": 5}),
    )

    def clean_nombre(self):
        nombre = self.cleaned_data.get("nombre")
        if nombre and any(char.isdigit() for char in nombre):
            raise forms.ValidationError("El nombre no puede contener números.")
        return nombre
