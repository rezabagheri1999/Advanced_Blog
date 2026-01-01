from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import PostSerializer, CategorySerializer
from blog.models import Post, Category
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework.decorators import permission_classes
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly, IsAdminUser
from rest_framework.views import APIView
from rest_framework import mixins
from rest_framework.generics import GenericAPIView, ListAPIView, ListCreateAPIView, RetrieveAPIView, RetrieveUpdateAPIView, RetrieveDestroyAPIView, RetrieveUpdateDestroyAPIView
from rest_framework import viewsets
from rest_framework.viewsets import ModelViewSet  
from rest_framework.decorators import action 
from .permissions import IsOwnerOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .paginations import DefaultPagination




# data = {
#     'id':1,
#     'title':'Hello ! '
# }

# @api_view(['GET','POST'])
# def postlist(request):
#     posts = Post.objects.filter(status=True)
#     serializer = PostSerializer(posts,many=True)
#     return Response(serializer.data) 




# @api_view(['GET','POST '])
# def postlist(request):
#     if request.method =='GET':
#         posts = Post.objects.filter(status=True)
#         serializer = PostSerializer(posts,many=True)
#         return Response(serializer.data) 
#     elif request.method == 'POST':
#         return Response(serializer.data)






# @api_view(['GET','POST','DELETE'])
# @permission_classes([IsAuthenticated])
# def postlist(request):
#     if request.method == 'GET':
#         posts = Post.objects.filter(status=True)
#         serializer = PostSerializer(posts,many=True)
#         return Response(serializer.data)
#     elif request.method == 'POST':
#         serializer = PostSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         else:
#             return Response(serializer.error)
#     elif request.method =='DELETE':
#         post.delete()
#         return Response({'detail':'Item has been deleted successfully'},status=status.HTTP_204_NO_CONTENT)





# class PostList(APIView):
#     permission_classes = [IsAuthenticated]
#     serializer_class = PostSerializer

#     def get(self,request):
#         posts = Post.objects.filter(status=True)
#         serializer = PostSerializer(posts,many=True)
#         return Response(serializer.data)

#     def post(self,request):
#         serializer = PostSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data)




 

# class PostList(GenericAPIView,mixins.ListModelMixin,mixins.CreateModelMixin):
#     permission_classes = [IsAuthenticated]
#     serializer_class = PostSerializer
#     queryset = Post.objects.filter(status=True)

#     def get(self,request,*args,**kwargs):
#         return self.list(request,*args,**kwargs)

#     def post(self,request,*args,**kwargs):
#         return self.create(request,*args,**kwargs)


    


#     # def get(self,request):
#     #     # posts = Post.objects.filter(status=True)
#     #     queryset = self.get_queryset()
#     #     serializer = self.serializer_class(queryset,many=True)
#     #     return Response(serializer.data)

#     # def post(self,request):
#     #     serializer = self.serializer_class(data=request.data) # we will refer to PostSerializer by self.serializer_class
#     #     serializer.is_valid(raise_exception=True)
#     #     serializer.save()
#     #     return Response(serializer.data)








class PostList(ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = PostSerializer
    queryset = Post.objects.filter(status=True)



    



####################################################################
####################################################################
####################################################################



# @api_view()
# def postDetail(request, id):
#     try:
#         post = Post.objects.get(pk=id)
#         serializer = PostSerializer(post)
#         return Response(serializer.data)
#     except Post.DoesNotExist:
#         return Response({'detail':'post does not exist'},status=status.HTTP_404_NOT_FOUND)
#         # return Response({"detail":'Post does not exist'},status=404 )

# -------------------------------------------------------------


 
# @api_view()
# def postDetail(request,id):
#     post = get_object_or_404(Post,pk=id)
#     serializer = PostSerializer(post)
#     return Response(serializer.data)

# -------------------------------------------------------------


# @api_view(['GET','PUT','DELETE'])
# def postDetail(request,id):
#     post = get_object_or_404(Post,pk=id,status=True)
#     if request.method=='GET':
#         serializer = PostSerializer(post)
#         return Response(serializer.data)
#     elif request.method=='PUT':
#         serializer = PostSerializer(post,data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data)  
#     elif request.method =='DELETE':
#         post.delete()
#         return Response({'detail':'Item has been deleted successfully'},status=status.HTTP_204_NO_CONTENT)  


# -------------------------------------------------------------


# -------------------------------------------------------------




# class PostDetail(APIView):
#     permission_classes = [IsAuthenticatedOrReadOnly]
#     serializer_class = PostSerializer

#     def get(self,request,id):
#         post = get_object_or_404(Post,pk=id,status=True)
#         serializer = self.serializer_class(post) # refred to serializer class in above in PostList class 
#         return Response(serializer.data)

#     def put(self,request,id):
#         post  = get_object_or_404(Post,pk=id,status=True)
#         serializer = PostSerializer(post,data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data)

#     def delete(self,request,id):
#        post = get_object_or_404(Post,pk=id,status=True)
#        post.delete()
#        return Response({"detail":'item has been removed successfully'},status=status.HTTP_204_NO_CONTENT) 




# -------------------------------------------------------------




# class PostDetail(GenericAPIView,mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin):
#     permission_classes = [IsAuthenticatedOrReadOnly]
#     serializer_class = PostSerializer
#     queryset = Post.objects.filter(status=True)
#     # lookup_field = 'id'

#     def get(self,request,*args,**kwargs):
#         return self.retrieve(request,*args,**kwargs)


#     def put(self,request,*args,**kwargs):
#         return self.update(request,*args,**kwargs)


#     def delete(self,request,*args,**kwargs):
#         return self.destroy(request,*args,**kwargs)
    


# -------------------------------------------------------------



class PostDetail(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    serializer_class = PostSerializer
    queryset = Post.objects.filter(status=True)


 # -------------------------------------------------------------



# class PostViewSet(viewsets.ViewSet):
#     permission_classes = [IsAuthenticatedOrReadOnly]
#     serializer_class = PostSerializer
#     queryset = Post.objects.filter(status=True)


#     def list(self,request):
#         serializer = self.serializer_class(self.queryset,many=True)
#         return Response(serializer.data)

#     def retrieve(self,request,pk=None):
#         post_object = get_object_or_404(self.queryset,pk=pk)
#         serializer = self.serializer_class(post_object)
#         return Response(serializer.data)

#     def create(self,request):
#         pass

#     def update(self,request,pk=None):
#         pass

#     def partial_update(self,request,pk=None):
#         pass
    
#     def destroy(self,request,pk=None):
#         pass



# -------------------------------------------------------------

 


# class PostModelViewSet(viewsets.ModelViewSet):
#     permission_classes = [IsAuthenticatedOrReadOnly]
#     serializer_class = PostSerializer
#     queryset = Post.objects.filter(status=True)

 


# class CatetoryModelViewSet(viewsets.ModelViewSet):
#     permission_classes = [IsAuthenticatedOrReadOnly]
#     serializer_class = CategorySerializer
#     queryset = Category.objects.all()



# -------------------------------------------------------------



# class PostModelViewSet(viewsets.ModelViewSet):
#     permission_classes = [IsAuthenticatedOrReadOnly,IsOwnerOrReadOnly]
#     serializer_class = PostSerializer
#     queryset = Post.objects.filter(status=True)

 
#     @action(methods=['get'],detail=False)
#     def get_ok(self,request):
#         return Response({'detail':'Ok'})

# class CatetoryModelViewSet(viewsets.ModelViewSet):
#     permission_classes = [IsAuthenticatedOrReadOnly]
#     serializer_class = CategorySerializer
#     queryset = Category.objects.all()


# ---------------------------------------------------------------


# class PostModelViewSet(viewsets.ModelViewSet):
#     permission_classes = [IsAuthenticatedOrReadOnly,IsOwnerOrReadOnly]
#     serializer_class = PostSerializer
#     queryset = Post.objects.filter(status=True)

 
#     @action(methods=['get'],detail=False)
#     def get_ok(self,request):
#         return Response({'detail':'Ok'})

# class CatetoryModelViewSet(viewsets.ModelViewSet):
#     permission_classes = [IsAuthenticatedOrReadOnly]
#     serializer_class = CategorySerializer
#     queryset = Category.objects.all()



# --------------------------------------------------------------

# class PostModelViewSet(viewsets.ModelViewSet):
#     permission_classes = [IsAuthenticatedOrReadOnly,IsOwnerOrReadOnly]
#     serializer_class = PostSerializer
#     queryset = Post.objects.filter(status=True)
#     filter_backends = [DjangoFilterBackend]
#     filterset_fields = ['category','author','status']

 
#     @action(methods=['get'],detail=False)
#     def get_ok(self,request):
#         return Response({'detail':'Ok'})

# class CatetoryModelViewSet(viewsets.ModelViewSet):
#     permission_classes = [IsAuthenticatedOrReadOnly]
#     serializer_class = CategorySerializer
#     queryset = Category.objects.all()


# -------------------------------------------------------------

# class PostModelViewSet(viewsets.ModelViewSet):
#     permission_classes = [IsAuthenticatedOrReadOnly,IsOwnerOrReadOnly]
#     serializer_class = PostSerializer
#     queryset = Post.objects.filter(status=True)
#     filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
#     filterset_fields = ['category','author','status']
#     search_fields = ['title','content']
#     ordering_fields = ['published_date','category','status']
#     pagination_class = DefaultPagination


 
#     @action(methods=['get'],detail=False)
#     def get_ok(self,request):
#         return Response({'detail':'Ok'})

# class CatetoryModelViewSet(viewsets.ModelViewSet):
#     permission_classes = [IsAuthenticatedOrReadOnly]
#     serializer_class = CategorySerializer
#     queryset = Category.objects.all()


# -------------------------------------------------------


class PostModelViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticatedOrReadOnly,IsOwnerOrReadOnly]
    serializer_class = PostSerializer
    queryset = Post.objects.filter(status=True)
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    filterset_fields = {'category':['exact','in'],'author':['exact'],'status':['exact']}
    search_fields = ['title','content']
    ordering_fields = ['published_date','category','status']
    pagination_class = DefaultPagination


 
    @action(methods=['get'],detail=False)
    def get_ok(self,request):
        return Response({'detail':'Ok'})

class CatetoryModelViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticatedOrReadOnly]
    serializer_class = CategorySerializer
    queryset = Category.objects.all()
