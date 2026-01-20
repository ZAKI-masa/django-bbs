from django.db import models

# Create your models here.
class Article(models.Model):
    content=models.CharField(max_length=200)#sどんな値を入力するかによってフィールドを選択する今回は文字列//
    user_name=models.CharField(max_length=100,null=True)

    def __str__(self):
        return self.content