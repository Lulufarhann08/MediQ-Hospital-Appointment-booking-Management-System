from django.shortcuts import render, get_object_or_404
from clinic.models import DoctorDb,AppointmentDb
from clinic.serializers import DoctorSerializer,AppointmentSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from datetime import datetime,timedelta,time,date


# Create your views here.

class DoctorListCreateView(APIView):
    def get(self,request):
        qs = DoctorDb.objects.all()
        serializer_instance = DoctorSerializer(qs,many=True)
        return Response(data=serializer_instance.data)
    
    def post(self,request):
        form_data = request.data 
        serializer_instance = DoctorSerializer(data=form_data)
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(data=serializer_instance.data)
        else:
            return Response(data=serializer_instance.errors)
        
class DoctorRetrieveUpdateDelete(APIView):
    def get(self,request,pk):
        qs = get_object_or_404(DoctorDb, id=pk)
        serializer_instance = DoctorSerializer(qs)
        return Response(data= serializer_instance.data)

    def put(self,request,pk):
        form_data = request.data 
        doctor_data = get_object_or_404(DoctorDb , id=pk)
        serializer_instance = DoctorSerializer(data=form_data, instance=doctor_data)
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
        qs = AppointmentDb.objects.all()
        serializer_instance = AppointmentSerializer(qs, many=True)
        return Response(data= serializer_instance.data)
    
    def post(self,request):
        form_data = request.data 
        serializer_instance = AppointmentSerializer(data=form_data)
        if serializer_instance.is_valid():
            form_data = request.data   
            appointment_date = serializer_instance.validated_data.get("appointment_date")
            
            today = date.today()   
            if appointment_date < today:
                return Response(data={
                    "Message": "Previous day appointment not allowed.."
                })
                                
            doctor_id = serializer_instance.validated_data.get("doctor_id")
            
            last_appointment = AppointmentDb.objects.filter(
                appointment_date = appointment_date,
                doctor_id = doctor_id
            ).order_by("-token_number").first()
            
            # last_appointment = [Anupriya,987654321, 3, 29-12-26, 12,......]
            # last_appointment = None
             
            
            if last_appointment is None:
                form_data["token_number"] = 1
                form_data["appointment_time"] = time(10,0)
                
            else:
                form_data["token_number"] = last_appointment.token_number + 1
                current_time = datetime.combine(appointment_date, last_appointment.appointment_time)
                next_time = current_time + timedelta(minutes=15)
                
                
                # Adding break time
                if next_time.time() == time(12, 30):
                    next_time = datetime.combine(appointment_date, time(13,30))
                    
                # Slot Completion
                if next_time.time() == time(17, 0):
                    return Response(data={
                        "Message": "Slot completed..."
                    })
                    
    
                form_data["appointment_time"] = next_time
                
            qs = AppointmentDb.objects.create(**form_data)
            serializer_instance = AppointmentSerializer(qs)  
            
             
            return Response(data={
                "Success" : "Your appointment is booked...!",
                "Token Number" : form_data["token_number"],
                "Appointment Time" : form_data["appointment_time"]
            })
        else:
            return Response(data=serializer_instance.errors)
class AppointmentDeleteview(APIView):
     def delete(self,request,pk):
            Appoinment_object = get_object_or_404(AppointmentDb, id=pk)
            Appoinment_object.delete()
            return Response(data={
                "Message" : "Data deleted successfully...!"
            })
            