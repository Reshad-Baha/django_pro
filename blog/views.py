from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404
# from django.http import HttpResponse, JsonResponse
from .models import Article, Category

# Create your views here.
def home(request):
    article_list = Article.objects.published()
    paginator = Paginator(article_list, 4) #در این قسمت تعیین میکنیم که چه تعداد پوست در صفحه اصلی ما نمایش داده شود.
    page = request.GET.get('page')
    articles = paginator.get_page(page)
    
    context = {
        # 'articles': Article.objects.all()
        'articles': articles, #filter(status='p'), # .order_by('-publish') برای اینکه ضرورت به این نباشد آدرینگ را در مودل ها ایجاد میکنیم.
    }
    return render(request, 'blog/home.html', context)


def detail(request, slug):
    context = {
        'article': get_object_or_404(Article.objects.published(), slug=slug)
    }
    return render(request, 'blog/detail.html', context)

def category(request, slug):
    context = {
        'category': get_object_or_404(Category, slug=slug, status = True)
    }
    return render(request, 'blog/category.html', context)