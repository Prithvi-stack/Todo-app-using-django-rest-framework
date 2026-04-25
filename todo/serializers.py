

from rest_framework import serializers
from .models import Task, Tag

class TaskSerializer(serializers.ModelSerializer):
    tag_list = serializers.CharField(write_only=True, required=False)
    tags = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'completed', 'tags', 'tag_list']

    def get_tags(self, obj):
        return [tag.name for tag in obj.tags.all()]

    def create(self, validated_data):
        tag_data = validated_data.pop('tag_list', '')
        task = Task.objects.create(**validated_data)

        user = self.context['request'].user

        tag_names = [t.strip() for t in tag_data.split(',') if t.strip()]

        for name in tag_names:
            tag, _ = Tag.objects.get_or_create(name=name, user=user)
            task.tags.add(tag)

        return task

    def update(self, instance, validated_data):
        tag_list = validated_data.pop('tag_list', None)

        instance = super().update(instance, validated_data)

        if tag_list is not None:
            instance.tags.clear()
            tag_names = [t.strip() for t in tag_list.split(',') if t.strip()]
            for name in tag_names:
                tag, _ = Tag.objects.get_or_create(name=name, user=instance.user)
                instance.tags.add(tag)

        return instance
    
