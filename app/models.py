from django.db import models

# Create your models here.

class Admin(models.Model):
    id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=20)
    password = models.CharField(max_length=20)

class Press(models.Model):
    id = models.AutoField(primary_key=True)
    pressname = models.CharField(max_length=200)
    pressaddress = models.CharField(max_length=200)

    def __str__(self):
        return (f"出版社名称：{self.pressname}, 出版社地址：{self.pressaddress}")


class Book(models.Model):
    id = models.AutoField(primary_key=True)
    bookname = models.CharField(max_length=200)
    bookauthor = models.CharField(max_length=200)
    bookprice = models.DecimalField(max_digits=6, decimal_places=2)
    bookimg = models.CharField(max_length=200)
    # pubdate = models.DateField()
    # 外键字段
    press = models.ForeignKey(to = "Press", on_delete=models.SET_NULL,null=True,blank=True)

    def __str__(self):
        return self.bookname

class BookType(models.Model):
    id = models.AutoField(primary_key=True)
    typename = models.CharField(max_length=200)
    books = models.ManyToManyField(to = "Book")

# class Booktype_book(models.Model):
#     id = models.AutoField(primary_key=True)
#     book = models.ForeignKey(to = "Book", on_delete=models.SET_NULL,null=True,blank=True)
#     booktype = models.ForeignKey(to = "BookType", on_delete=models.SET_NULL,null=True,blank=True)

























