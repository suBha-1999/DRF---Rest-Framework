# from django.shortcuts import render
# from django.http import JsonResponse
from Teapp.models import TeaTypes
from employees.models import Employee
from .serializers import TeaSerializer, EmployeeSerialiser
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.views import APIView

# Create your views here.

#-----------------THIS IS STATIC DATA---------------------

# def studentView(request):
#     student = {
#         'id': 1,
#         'name': 'subha',
#         'age': 26
#         }
#     return JsonResponse(student)

#-----------------------THIS IS DYNAMIC DATA-----------------
# def TeaAPI(request):
#     teatypes = TeaTypes.objects.all()
#     return JsonResponse(teatypes, safe = False)
#     print(teatypes)

# here we are getting
#   Object of type QuerySet is not JSON serializable -----> here we have 2 option 1. we take one by one input and convert into list  ....> manual serialization
#                                                                                 2. use django rest framework for serialization

# -------------Manual serialization------- is nothing but convrt quaryset into list-
# def TeaAPI(request):
#     teatypes = TeaTypes.objects.all()
#     tea_list = list(teatypes.values())
#     return JsonResponse(tea_list, safe = False)  # safe = False, because JsonResponse accepts dictionary as input, but here you pass other datatypes<queryset>, 
    #                                               gives error, so we are informing that we are passing other datatype please proceed.


### there is a problem with manual serialization technique while you developing in industry, because we have much powerfull tool for develop.

# ------------------------// rest framwork provide-------------SERIALIZER//---------------------
# it is the process of converting a model object or queryset into json format and the other format that client requiresssssss..................

#   in one line serilizer ---------------> Transletor

@api_view(['GET', 'POST'])
def TeaAPI(request):
    if request.method == 'GET':
        # get all the data from the teapp Table
        types = TeaTypes.objects.all()
        serializer = TeaSerializer(types, many=True)
        return Response(serializer.data, status= status.HTTP_200_OK)

    elif request.method == 'POST':
        serializer = TeaSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status= status.HTTP_201_CREATED)
        
#        print(serializer.errors) # if you want to see error
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)




@api_view(['GET','PUT'])
def TeaAPIid(request, pk):
    try:
        types = TeaTypes.objects.get(pk=pk)
    except TeaTypes.DoesNotExist:
        return Response(status = status.HTTP_400_NOT_FOUND)

    if request.method == 'GET':
        serializer = TeaSerializer(types)
        return Response(serializer.data, status= status.HTTP_200_OK)

    elif request.method == 'PUT':
        serializer = TeaSerializer(types, data = request.data) # here we need to provide types 
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status= status.HTTP_200_OK)
        
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)














#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#                                  Section belongs to EMPLOYEES --------CLASS based views
#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

class Employee(APIView):
    def get(self, request):
        employees = Employee.objects.all()
        serializer = EmployeeSerialiser(employees, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
