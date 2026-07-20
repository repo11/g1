from django import forms
from .models import Question, Quiz
class QuizForm(forms.ModelForm):
    class Meta: model=Quiz; fields=['title','subject','duration']
class QuestionForm(forms.ModelForm):
    options_text=forms.CharField(widget=forms.Textarea, required=False, help_text='One option per line')
    class Meta: model=Question; fields=['subject','quiz','question_type','question_text','options_text','answer','explanation','difficulty','tolerance']
    def clean(self):
        data=super().clean(); opts=data.get('options_text','')
        self.instance.options=[o.strip() for o in opts.splitlines() if o.strip()]
        return data
    def save(self, commit=True):
        obj=super().save(False); obj.options=self.instance.options; obj.full_clean()
        if commit: obj.save()
        return obj
