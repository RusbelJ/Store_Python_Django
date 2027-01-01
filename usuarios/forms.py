from django import forms
from django.contrib.auth.forms import UserCreationForm

class RegistroForm(UserCreationForm):
    email = forms.EmailField(label='Correo electrónico')

    class Meta(UserCreationForm.Meta):
        fields = ('username', 'email')

    def clean_email(self):
        email = self.cleaned_data['email'].lower()
        if self._meta.model.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('Ya existe una cuenta con este correo.')
        return email
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        datos = {
            'username':  ('Nombre de usuario', 'Ej. art_creativo', 'Letras, números y @ . + - _'),
            'email':     ('Correo electrónico', 'tu@correo.com', ''),
            'password1': ('Contraseña', 'Crea una contraseña segura', 'Mínimo 8 caracteres, no solo números'),
            'password2': ('Confirmar contraseña', 'Repite tu contraseña', ''),
            }
        for nombre, (etiqueta, ejemplo, ayuda) in datos.items():
            campo = self.fields[nombre]
            campo.label = etiqueta
            campo.help_text = ayuda
            campo.widget.attrs['placeholder'] = ejemplo