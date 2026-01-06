from rest_framework import serializers
from blog.models import Post, Category
from accounts.models import Profile



# class PostSerializer(serializers.Serializer):
#     id = serializers.IntegerField()
#     title = serializers.CharField(max_length=255)
#     content = serializers.CharField(max_length=255)




# class PostSerializer(serializers.Serializer):
#     id = serializers.IntegerField()
#     title = serializers.CharField(max_length=255)
#     content = serializers.CharField(max_length=255)

# ----------------------------------------------------------------
# class PostSerializer(serializers.ModelSerializer):
#     snippet = serializers.ReadOnlyField(source='get_snippet')
#     relative_url = serializers.URLField(source='get_absolute_api_url',read_only=True)
#     # content = serializers.ReadOnlyField()
#     # content = serializers.CharField(read_only=True)
#     class Meta:
#         model = Post
#         fields = ['id','author','title','content','snippet','category','status','relative_url','created_at','published_date','status']
#         read_only_fields = ['author']





# class CategorySerializer(serializers.ModelSerializer):

#     class Meta:
#         model = Category
#         fields = ['id','name']






# -------------------------------------------------------------------


# class PostSerializer(serializers.ModelSerializer):
#     snippet = serializers.ReadOnlyField(source='get_snippet')
#     relative_url = serializers.URLField(source='get_absolute_api_url',read_only=True)
#     absolute_url = serializers.SerializerMethodField(method_name='get_abs_url')

#     # content = serializers.ReadOnlyField()
#     # content = serializers.CharField(read_only=True)
#     class Meta:
#         model = Post
#         fields = ['id','author','title','content','snippet','category','status','relative_url','absolute_url','created_at','published_date','status']
#         read_only_fields = ['author']


#     def get_abs_url(self,obj): # get_ is for refer the above field named : absolute url 
#         request = self.context.get('request')
#         return request.build_absolute_uri(obj)



# class CategorySerializer(serializers.ModelSerializer):

#     class Meta:
#         model = Category
#         fields = ['id','name']

# ------------------------------------------------------------------



# class PostSerializer(serializers.ModelSerializer):
#     snippet = serializers.ReadOnlyField(source='get_snippet')
#     relative_url = serializers.URLField(source='get_absolute_api_url',read_only=True)
#     absolute_url = serializers.SerializerMethodField(method_name='get_abs_url')
#     category = serializers.SlugRelatedField(many=False,slug_field = 'name',queryset=Category.objects.all())

#     # content = serializers.ReadOnlyField()
#     # content = serializers.CharField(read_only=True)
#     class Meta:
#         model = Post
#         fields = ['id','author','title','content','snippet','category','status','relative_url','absolute_url','created_at','published_date','status']
#         read_only_fields = ['author']


#     def get_abs_url(self,obj): # get_ is for refer the above field named : absolute url 
#         request = self.context.get('request')
#         return request.build_absolute_uri(obj)

#     def to_representation(self,instance):
#         return super().to_representation(instance)


# class CategorySerializer(serializers.ModelSerializer):

#     class Meta:
#         model = Category
#         fields = ['id','name'] 

# -------------------------------------------------------------------------------------


# class PostSerializer(serializers.ModelSerializer):
#     snippet = serializers.ReadOnlyField(source='get_snippet')
#     relative_url = serializers.URLField(source='get_absolute_api_url',read_only=True)
#     absolute_url = serializers.SerializerMethodField(method_name='get_abs_url')
#     category = serializers.SlugRelatedField(many=False,slug_field = 'name',queryset=Category.objects.all())

#     # content = serializers.ReadOnlyField()
#     # content = serializers.CharField(read_only=True)
#     class Meta:
#         model = Post
#         fields = ['id','author','title','content','snippet','category','status','relative_url','absolute_url','created_at','published_date','status']
#         read_only_fields = ['author']


#     def get_abs_url(self,obj): # get_ is for refer the above field named : absolute url 
#         request = self.context.get('request')
#         return request.build_absolute_uri(obj)

#     def to_representation(self,instance):
#         rep = super().to_representation(instance)
#         rep.pop('snippet',None)
#         # rep['name'] = 'Reza'
#         # rep['title'] = 'title edited'
#         rep['category'] = CategorySerializer(instance.category).data
#         return rep


# class CategorySerializer(serializers.ModelSerializer):

#     class Meta:
#         model = Category
#         fields = ['id','name'] 

# ----------------------------------------------------------------------------------

# class PostSerializer(serializers.ModelSerializer):
#     snippet = serializers.ReadOnlyField(source='get_snippet')
#     relative_url = serializers.URLField(source='get_absolute_api_url',read_only=True)
#     absolute_url = serializers.SerializerMethodField(method_name='get_abs_url')
#     category = serializers.SlugRelatedField(many=False,slug_field = 'name',queryset=Category.objects.all())

#     # content = serializers.ReadOnlyField()
#     # content = serializers.CharField(read_only=True)
#     class Meta:
#         model = Post
#         fields = ['id','author','image','title','content','snippet','category','status','relative_url','absolute_url','created_at','published_date','status']
#         read_only_fields = ['author']


#     def get_abs_url(self,obj): # get_ is for refer the above field named : absolute url 
#         request = self.context.get('request')
#         return request.build_absolute_uri(obj)

#     def to_representation(self,instance):
#         request = self.context.get('request')
#         rep = super().to_representation(instance)
#         if request.parser_context.get('kwargs').get('pk'):
#             rep.pop('snippet',None)
#             rep.pop('relative_url',None)
#             rep.pop('absolute_url',None)
#         else:
#             rep.pop('content',None)

#         rep['category'] = CategorySerializer(instance.category).data
#         return rep


# class CategorySerializer(serializers.ModelSerializer):

#     class Meta:
#         model = Category
#         fields = ['id','name'] 



# --------------------------------------------------------------------------------------
class PostSerializer(serializers.ModelSerializer):
    snippet = serializers.ReadOnlyField(source='get_snippet')
    relative_url = serializers.URLField(source='get_absolute_api_url',read_only=True)
    absolute_url = serializers.SerializerMethodField(method_name='get_abs_url')
    category = serializers.SlugRelatedField(many=False,slug_field = 'name',queryset=Category.objects.all())

    # content = serializers.ReadOnlyField()
    # content = serializers.CharField(read_only=True)
    class Meta:
        model = Post
        fields = ['id','author','image','title','content','snippet','category','status','relative_url','absolute_url','created_at','published_date','status']
        read_only_fields = ['author']


    def get_abs_url(self,obj): # get_ is for refer the above field named : absolute url 
        request = self.context.get('request')
        return request.build_absolute_uri(obj)

    def to_representation(self,instance):
        request = self.context.get('request')
        rep = super().to_representation(instance)
        if request.parser_context.get('kwargs').get('pk'):
            rep.pop('snippet',None)
            rep.pop('relative_url',None)
            rep.pop('absolute_url',None)
        else:
            rep.pop('content',None)

        rep['category'] = CategorySerializer(instance.category,context={'request':request}).data
        return rep

    def create(self,validated_date):
        validated_date['auther'] = Profile.objects.get(user__id = self.context.get('request').user.id)    
        return super().create(validated_date)


class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category
        fields = ['id','name'] 

