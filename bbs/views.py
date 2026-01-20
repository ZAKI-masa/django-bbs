from django.shortcuts import render, get_object_or_404  # オブジェクト取得か404エラーを表示
from django.http import HttpResponse
from .models import Article
from .forms import ArticleForm,SearchForm
# Create your views here.


def index(request):  # リクエストを受け取ったらWebページを返す
    searchform=SearchForm(request.GET)
    if searchform.is_valid():
        keyword=searchform.cleaned_data['keyword']#バリデーション済みの安全なデータが格納される
        articles=Article.objects.filter(content__contains=keyword).order_by('-id')
    else:
        searchform=SearchForm()
        articles=Article.objects.all().order_by('-id')
    # articles = Article.objects.all().order_by('-id')
    context = {
        'message': "Welcome my BBS",
        'articles': articles,
        'searchform':searchform,
    }
    return render(request, "bbs/index.html", context)
    # 検索にかかるならその記事を　その他の場合全権取得


def detail(request, id):  # ブラウザから送信されたrequestとidを受け取る
    # データベースのArticleテーブルから、主キー（pk）＝idのレコードを1件だけ取り出す。
    article = get_object_or_404(Article, pk=id)
    context = {
        'message': 'ページID '+str(id),
        'article': article,
    }
    return render(request, "bbs/detail.html", context)


def create(request):
    if request.method == 'POST':

        articleForm = ArticleForm(request.POST)

        if articleForm.is_valid():

            article = articleForm.save()
    context = {
        'message': str(article.id)+"をArticleに追加",
        'article': article,
    }
    return render(request, 'bbs/detail.html', context)


def delete(request, id):
    article = get_object_or_404(Article, pk=id)
    article.delete()

    articles = Article.objects.all().order_by('-id')
    context = {
        'message':'ページID:'+str(id)+'を削除しました',
        'articles':articles,
    }
    return render(request, 'bbs/index.html', context)


def new(request):
    articleForm=ArticleForm()

    context={
        "message":"新しい投稿",
        "articleForm":articleForm,
    }
    return render(request,"bbs/new.html",context)



def edit(request,id):
    article=get_object_or_404(Article,pk=id)
    articleForm=ArticleForm(instance=article)

    context={
        'message':'ページID:'+ str(id) +"を編集",
        'article':article,
        'articleForm':articleForm,
        }
    return render(request,'bbs/edit.html',context)


def update(request,id):
    if request.method=='POST':
        article=get_object_or_404(Article,pk=id)
        articleForm=ArticleForm(request.POST,instance=article)
        if articleForm.is_valid():
            article.save()

    context={
        'message':'ページID:'*str(id)+"を更新",
        'article':article,
    }
    return render(rquest,'bbs/detail.html',context)