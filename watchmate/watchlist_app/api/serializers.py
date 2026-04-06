from rest_framework import serializers
from watchlist_app.models import Movie

# def description_length(value):
#     if len(value) < 5:
#         raise serializers.ValidationError('Description is too short')
#     return value 

# class MovieSerializer(serializers.Serializer):
#     id = serializers.IntegerField(read_only=True)
#     name = serializers.CharField()
#     description = serializers.CharField(validators = [description_length])
#     active = serializers.BooleanField()
    
#     def create(self, validated_data):
#         return Movie.objects.create(**validated_data)
    
#     def update(self, instance, validated_data):
#         instance.name = validated_data.get('name', instance.name)
#         instance.description = validated_data.get('description', instance.description)
#         instance.active = validated_data.get('active', instance.active)
#         instance.save()
#         return instance

class MovieSerializer(serializers.ModelSerializer):
    
    len_name = serializers.SerializerMethodField()
    
    def get_len_name(self , object):
        return len(object.name)
    
    class Meta:
        model = Movie
        fields = "__all__"
        # exclude = ['description']
        # fields = ['id' , 'description' , 'active']
        
        

    def validate_name(self, value):
        if len(value) < 2:
            raise serializers.ValidationError("Name is too short")
        return value
      
    def validate(self, data):
        if data['name'] == data['description']:
            raise serializers.ValidationError('Title and description should be different')
        return data
            