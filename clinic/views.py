from django.shortcuts import render, get_object_or_404
from clinic.models import DoctorDb,AppointmentDb
from clinic.serializers import Doctor_Serializer,AppointmentSerializer
from rest_framework.views import APIView
from rest_framework.response import Response


# Create your views here.

class DoctorListCreateView(APIView):
    def get(self,request):
        qs = DoctorDb.objects.all()
        serializer_instance = Doctor_Serializer(qs,many=True)
        return Response(data=serializer_instance.data)
    
    def post(self,request):
        form_data = request.data 
        serializer_instance = Doctor_Serializer(data=form_data)
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(data=serializer_instance.data)
        else:
            return Response(data=serializer_instance.errors)
        
class DoctorRetrieveUpdateDelete(APIView):
    def get(self,request,pk):
        qs = get_object_or_404(DoctorDb, id=pk)
        serializer_instance = Doctor_Serializer(qs)
        return Response(data= serializer_instance.data)

    def put(self,request,pk):
        form_data = request.data 
        doctor_data = get_object_or_404(DoctorDb , id=pk)
        serializer_instance = Doctor_Serializer(data=form_data, instance=doctor_data)
        if serializer_instance.is_valid():
           serializer_instance.save()
           return Response(data=serializer_instance.data)
        else:
            return Response(data=serializer_instance.errors)
        
    def delete(self,request,pk):
        doctor_object = get_object_or_404(DoctorDb, id=pk)
        doctor_object.delete()
        return Response(data={
            "Message" : "Data deleted successfully...!"
        })
        
        
class AppointmnetListCreateView(APIView):
    def get(self, request):
        qs = request.data 
        serializer_instance = AppointmentSerializer(qs, many=True)
        return Response(data= serializer_instance.data)
    
    def post(self,request):
        form_data = request.data 
        serializer_instance = AppointmentSerializer(data=form_data)
        if serializer_instance.is_valid():
            #actual_data = serializer_instance.validated_data
            serializer_instance.save()
            return Response(data={
                "Success" : "Your appointment is booked...!",
                "Token_Number" : form_data["patient_name"]     # change the patient_name as token_number
            })
        else:
            return Response(data=serializer_instance.errors)
