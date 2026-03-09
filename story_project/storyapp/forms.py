from django import forms

class ImageForm(forms.Form):
    name = forms.CharField(label='Hero Name')
    language = forms.ChoiceField(choices=[
        ('en','English'),
        ('kn','Kannada'),
        ('hi','Hindi'),
        ('ta','Tamil'),
        ('te','Telugu')
    ])
    image = forms.ImageField()