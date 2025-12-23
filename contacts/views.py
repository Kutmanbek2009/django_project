from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from contacts.models import Contact
from contacts.serializers import ContactSerializer
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view



class TestSerializer(APIView):
    def get(self, request):
        contacts = Contact.objects.all()
        serializer = ContactSerializer(contacts, many=True)
        return Response(serializer.data)


class ContactCreate(APIView):
    def post(self, request):
        serializer = ContactSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

class Contacts(APIView):
    def get(self, request):
        contacts = Contact


class Hello(APIView):
    def get(self, request):
        return Response({'message': 'Hello World'})

class Kadyrjan(APIView):
    def get(self, request):
        return Response({'first_name': 'Tynybekov',
                         'last_name': 'Kadyrjan',
                         'age': 16,
                         'email': 'Tynybekovkadyrjan63@gmail.com',})

class Namazbek(APIView):
    def get(self, request):
        return Response({'first_name': 'Kalyshev',
                         'last_name': 'Namazbek',
                         'age': 22,
                         'email': 'Namazbekov@gmail.com'})

class Malika(APIView):
    def get(self, request):
        return Response({'first_name': 'Tolgonbaeva',
                         'last_name': 'Malika',
                         'age': 16,
                         'email': 'Tolgonbaevamalika465@gmail.com'})

class Rayana(APIView):
    def get(self, request):
        return Response({'first_name': 'Madalova',
                         'last_name': 'Rayana',
                         'age': 16,
                         'email': 'Madalovarayana182@gmail.com'})

class Aidai(APIView):
    def get(self, request):
        return Response({'first_name': 'Temirkulova',
                         'last_name': 'Aidai',
                         'age': 17,
                         'email': 'Temirkulovaaidai120@gmail.com'})

class Kutmanbek(APIView):
    def get(self, request):
        return Response({'first_name': 'Shermakhamatov',
                         'last_name': 'Kutmanbek',
                         'age': 17,
                         'email': 'azizovichkutman@gmail.com'})




class ContactDetail(APIView):
    def get(self, request, pk):
        contact = get_object_or_404(Contact,id=pk)
        serializer = ContactSerializer(contact)
        return Response(serializer.data)

class ContactDelete(APIView):
    def delete(self, request, pk):
        contact = get_object_or_404(Contact,id=pk)
        contact.delete()
        return Response({'deleted':True})


class ContactUpdate(APIView):
    def put(self, request, pk):
        contact = get_object_or_404(Contact,id=pk)
        serializer = ContactSerializer(contact,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

@api_view(['GET'])
def contact_list(request):
    contacts = Contact.objects.all()
    ser = ContactSerializer(contacts, many=True)
    return Response(ser.data)

@api_view(['POST'])
def contact_create(request):
    serializer = ContactSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

@api_view(["DELETE"])
def contact_delete(request, pk):
    contact = get_object_or_404(Contact, id=pk)
    contact.delete()
    return Response({'deleted': True})











