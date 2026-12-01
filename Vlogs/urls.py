
from rest_framework.routers import DefaultRouter
from rest_framework_nested.routers import NestedSimpleRouter

from .views import (
    blog_view,
    category_view,
    CommentView,
    BlogReactionView,
)

router = DefaultRouter()

# Parent Router
router.register('blogs', blog_view, basename='blog')
router.register('categorys', category_view, basename='category')

# Nested Router
blog_router = NestedSimpleRouter(
    router,
    r'blogs',
    lookup='blog'
)

# Comments
blog_router.register(
    r'comments',
    CommentView,
    basename='blog-comments'
)

# Like / Dislike
blog_router.register(
    r'reaction',
    BlogReactionView,
    basename='blog-reaction'
)

urlpatterns = router.urls + blog_router.urls
