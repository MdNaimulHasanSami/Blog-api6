from django.shortcuts import get_object_or_404
from .models import Blog,Category,Comment,BlogReaction
from .serializer import VlogSerializer,CategotySerializer,CommmentSerializers
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated,IsAuthenticatedOrReadOnly
from .permissions import IsAuthorOrReadOnly
from rest_framework.response import Response
from rest_framework import status
from rest_framework.viewsets import ViewSet


class blog_view(ModelViewSet):
    queryset=Blog.objects.all()
    serializer_class=VlogSerializer
    permission_classes=[IsAuthorOrReadOnly,IsAuthenticatedOrReadOnly]


class category_view(ModelViewSet):
    queryset=Category.objects.all()
    serializer_class=CategotySerializer
    permission_classes=[IsAuthenticated]

class CommentView(ModelViewSet):
    serializer_class=CommmentSerializers
    permission_classes=[IsAuthorOrReadOnly,IsAuthenticatedOrReadOnly]


    def get_queryset(self):
        blog_pk = self.kwargs.get('blog_pk')
        return Comment.objects.filter(blog_id=blog_pk)
    
    def perform_create(self, serializer):
        blog_pk = self.kwargs.get('blog_pk')

        blog = get_object_or_404(Blog, id=blog_pk)

        serializer.save(
            user=self.request.user,
            blog=blog
        )

    





class BlogReactionView(ViewSet):

    permission_classes = [IsAuthenticated]

    def create(self, request, blog_pk=None):

        # URL থেকে Blog ID নেওয়া
        blog = get_object_or_404(Blog, id=blog_pk)

        # Request body থেকে reaction নেওয়া
        reaction_type = request.data.get('reaction')

        if reaction_type not in ['like', 'dislike']:
            return Response(
                {'error': 'Invalid reaction'},
                status=status.HTTP_400_BAD_REQUEST
            )

        reaction, created = BlogReaction.objects.get_or_create(
            user=request.user,
            blog=blog,
            defaults={'reaction': reaction_type}
        )

        if not created:

            if reaction.reaction == reaction_type:
                reaction.delete()
                message = 'Reaction removed'

            else:
                reaction.reaction = reaction_type
                reaction.save()
                message = 'Reaction updated'

        else:
            message = 'Reaction added'

        likes = blog.reactions.filter(reaction='like').count()
        dislikes = blog.reactions.filter(reaction='dislike').count()

        return Response({
            'message': message,
            'likes': likes,
            'dislikes': dislikes,
        })



















































# @api_view(['POST'])
# def blog_create(request):
#     serializer = VlogSerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data,status=status.HTTP_201_CREATED)
#     return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)

# @api_view(['GET'])
# def blog_view(request):

#     blogs = Blog.objects.all()

#     serializer = VlogSerializer(blogs, many=True)

#     return Response(serializer.data)



# @api_view(['GET'])
# def category_veiw(request):
#     category=Category.objects.all()
#     serializer=CategotySerializer(category,many=True)
#     return Response (serializer.data)



# @api_view(["POST"])
# def CategoryView(request):
#     serializer=CategotySerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data,status=status.HTTP_201_CREATED)

#     return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)



# @api_view(['PATCH'])
# def Blog_up(request, id):
#     blog = Blog.objects.get(id=id)

#     serializer = VlogSerializer(
#         blog,
#         data=request.data,
#         partial=True
#     )

#     if serializer.is_valid():
#         serializer.save()

#         return Response({
#             "message": "Blog updated successfully",
#             "data": serializer.data,
#             "status": blog.status
#         })

#     return Response(serializer.errors, status=400)

# @api_view(["PUT"])
# def blog_put(request,id):
#     blog=Blog.objects.get(id=id)
#     serializer=VlogSerializer(blog,data=request.data,partial=True)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data)
#     return Response(serializer.errors)

