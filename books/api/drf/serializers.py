from rest_framework import serializers


class AutorSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    nome = serializers.CharField(max_length=255)
    biografia = serializers.CharField(required=False, allow_null=True, allow_blank=True)
    is_active = serializers.BooleanField(read_only=True)
    versao = serializers.IntegerField(read_only=True)
    data_criacao = serializers.CharField(read_only=True)
    data_atualizacao = serializers.CharField(read_only=True)


class LivroSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    titulo = serializers.CharField(max_length=255)
    ano_publicacao = serializers.IntegerField()
    autor_id = serializers.IntegerField()
    autor = AutorSerializer(read_only=True)
    is_active = serializers.BooleanField(read_only=True)
    versao = serializers.IntegerField(read_only=True)
    data_criacao = serializers.CharField(read_only=True)
    data_atualizacao = serializers.CharField(read_only=True)
