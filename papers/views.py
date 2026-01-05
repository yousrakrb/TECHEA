from rest_framework.decorators import api_view
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from .models import Paper
from .serializers import PaperSerializer

@api_view(['GET'])
def paper_list(request):
    papers = Paper.objects.all()
    serializer = PaperSerializer(papers, many=True)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes(['IsAuthenticated']) 
def create_paper(request):
    serializer = PaperSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
