from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Item
from .serializers import ItemSerializer

@api_view(['GET','POST'])
def item_create_read(request):
    if request.method=='GET':    
        data=Item.objects.all()
        serializer=ItemSerializer(data,many=True)
        return Response(serializer.data)
    
    elif request.method=='POST':
        serializer=ItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['GET','PUT','DELETE'])
def item_update_delete(request,pk):
    try:
        item=Item.objects.get(id=pk)
    except Item.DoesNotExist:
        return Response({'error:Item not found'},
                        status=status.HTTP_404_NOT_FOUND)
        
            
    if request.method == 'GET':
        serializer = ItemSerializer(item) #python data gets converted to json
        return Response(serializer.data)
    
    
    elif request.method =='PUT': #update operation
        serializer = ItemSerializer(item, data = request.data)
        if serializer.is_valid(): #it checks the valid or not
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE': #delete the operation
        item.delete() #dletes the data permanently
        return Response(status=status.HTTP_204_NO_CONTENT) #display the msg if create operations fails