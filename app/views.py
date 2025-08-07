from django.shortcuts import render, redirect
from .models import Admin,Press,Book,BookType
import os


def login_view(request):
    # 当用户提交登录表单时（POST请求）
    if request.method == "POST":
        # 获取表单提交的用户名和密码
        username = request.POST.get("username")
        password = request.POST.get("password")

        # 验证用户是否存在
        if Admin.objects.filter(username=username, password=password).exists():
            # 登录成功，重定向到主页面
            return redirect("/presslist/")
        else:
            # 登录失败，返回登录页并提示错误
            return render(request, "login.html", {"msg": "用户名或密码错误！"})

    # 当用户访问登录页时（GET请求），直接返回登录表单页面
    else:
        return render(request, "login.html")



def pressadd(request):
    if request.method == "GET":
        return render(request, "pressadd.html")
    else:
        pressname = request.POST.get("pressname")
        pressaddress = request.POST.get("pressaddress")
        #调用orm执行请求
        Press.objects.create(pressname=pressname, pressaddress=pressaddress)

        return redirect("/presslist/")

def presslist(request):
    presslist = Press.objects.all()
    return render(request, "presslist.html", {"presslist": presslist})

def pressdelete(request):
    id = request.GET.get("id")
    #orm  对象状态转换
    Press.objects.filter(id=id).delete()
    return redirect("/presslist/")

def pressupdate(request):
    if request.method == "GET":
        #接参数
        id = request.GET.get("id")
        #调orm
        press = Press.objects.get(id=id)
        #跳页面
        return render(request, "pressupdate.html", {"press": press})
    else:

        # 接收页面要修改的数据跟id
        id = request.POST.get("id")
        pressname = request.POST.get("pressname")
        pressaddress = request.POST.get("pressaddress")

        # 修改第一步：通过id找到orm对象
        press = Press.objects.get(id=id)
        # 修改第二步：通过orm对象（持久化对象）设置要修改的属性
        press.pressname = pressname
        press.pressaddress = pressaddress
        # 修改第三步：执行持久化方法，完成修改功能
        press.save()

        return redirect("/presslist/")


def presssearch(request):
    # 获取查询参数
    pressname = request.POST.get('pressname', '')  # 提供默认空字符串

    # 检查参数是否有效
    if pressname:  # 只有当pressname有值时才执行查询
        presslist = Press.objects.filter(pressname__icontains=pressname)
    else:
        # 可以返回空列表或者所有结果，根据需求决定
        presslist = Press.objects.all()  # 或者 presslist = Press.objects.none()

    # 其他处理逻辑...
    return render(request, 'presslist.html', {'presslist': presslist})
def bookadd(request):
    if request.method == "GET":
        presslist = Press.objects.all()
        return render(request, "bookadd.html", {"presslist": presslist})
    else:
        bookname = request.POST.get("bookname")
        bookauthor = request.POST.get("bookauthor")
        bookprice = request.POST.get("bookprice")
        press = request.POST.get("press")

        bookimg_obj = request.FILES.get("bookimg")
        bookimg_name = bookimg_obj.name
        # 获取图片上传路径
        bookimg_path = "static/img"
        # 拼接向数据库存储的路径以及信息
        bookimg = os.path.join(bookimg_path, bookimg_name)
        with open(bookimg, 'wb') as f:
            for chunk in bookimg_obj.chunks():
                f.write(chunk)

        bookimg = "/" + bookimg
        #调用orm执行请求
        Book.objects.create(bookname=bookname, bookauthor=bookauthor, bookprice=bookprice, bookimg=bookimg, press_id=press)
        return redirect("/booklist/")

def booklist(request):
    booklist = Book.objects.all()
    return render(request, "booklist.html", {"booklist": booklist})

def booksearch(request):
    # 获取查询参数
    bookname = request.POST .get('bookname', '')  # 提供默认空字符串

    # 检查参数是否有效
    if bookname:  # bookname不为空时才执行查询
        booklist = Book.objects.filter(bookname__icontains=bookname)
    else:
        # 可以返回空列表或者所有结果，根据需求决定
        booklist = Book.objects.all()

    # 其他处理逻辑...
    return render(request, "booklist.html", {"booklist": booklist})

def bookupdate(request):
    if request.method == "GET":
        #接参数
        id = request.GET.get("id")
        #调orm
        book = Book.objects.get(id=id)
        # 查询所有出版社，将出版社显示到页面中下拉框循环展示
        presslist = Press.objects.all()
        #跳页面
        return render(request, "bookupdate.html", {"book": book, "presslist": presslist})
    else:
        id = request.POST.get("id")
        bookname = request.POST.get("bookname")
        bookauthor = request.POST.get("bookauthor")
        bookprice = request.POST.get("bookprice")
        press = request.POST.get("bookpress")

        bookimg_obj = request.FILES.get("bookimg")
        bookimg_name = bookimg_obj.name
        # 获取图片上传路径
        bookimg_path = "static/img"
        # 拼接向数据库存储的路径以及信息
        bookimg = os.path.join(bookimg_path, bookimg_name)
        with open(bookimg, 'wb') as f:
            for chunk in bookimg_obj.chunks():
                f.write(chunk)

        bookimg = "/" + bookimg


        #持久化对象
        book = Book.objects.get(id=id)
        book.bookname = bookname
        book.bookauthor = bookauthor
        book.bookprice = bookprice
        book.bookimg = bookimg
        book.press_id = press

        book.save()
        return redirect("/booklist/")

def bookdelete(request):
    id = request.GET.get("id")
    #orm  对象状态转换
    Book.objects.get(id=id).delete()
    return redirect("/booklist/")

def booktypelist(request):
    booklist = Book.objects.all()
    booktypelist = BookType.objects.all()
    return render(request, "booktypelist.html", {"booktypelist": booktypelist, "booklist": booklist})

def booktypeadd(request):
    if request.method == "GET":
        booklist = Book.objects.all()
        booktypelist = BookType.objects.all()
        return render(request, "booktypeadd.html" , {"booklist": booklist, "booktypelist": booktypelist})
    else:
        typename = request.POST.get("booktypename")
        bookids = request.POST.getlist("bookids")

        booktype = BookType.objects.create(typename=typename)
        #设置中间表
        booktype.books.set(bookids)

        return redirect("/booktypelist/")

def booktypeupdate(request):
    if request.method == "GET":
        id = request.GET.get("id")
        booktype = BookType.objects.get(id=id)
        booklist = Book.objects.all()
        booktypelist = BookType.objects.all()
        return render(request, "booktypeupdate.html", {"booktype": booktype, "booklist": booklist, "booktypelist": booktypelist})
    else:
        id = request.POST.get("id")
        bookids = request.POST.getlist("bookids")
        typename = request.POST.get("booktypename")


        booktype = BookType.objects.get(id=id)
        booktype.typename = typename
        booktype.books.set(bookids)

        return redirect("/booktypelist/")

def booktypedelete(request):
    id = request.GET.get("id")
    BookType.objects.get(id=id).delete()
    return redirect("/booktypelist/")


def booktypesearch(request):
    booklist = Book.objects.all()
    booktypename = request.POST.get('booktypename', '')  # 提供默认空字符串

    # 检查参数是否有效
    if booktypename:  # bookname不为空时才执行查询
        booktypelist = BookType.objects.filter(typename__icontains=booktypename)
    else:
        # 可以返回空列表或者所有结果，根据需求决定
        booktypelist = BookType.objects.all()

    # 其他处理逻辑...
    return render(request, "booktypelist.html", {"booktypelist": booktypelist})





































