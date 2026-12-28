from rest_framework import serializers
from clinic.models import DoctorDb, AppointmentDb


class Doctor_Serializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorDb
        # fields = ["id", "doctor_name", "specialization","experiance"]
        fields = "__all__"
        read_only_fields = ["id"]
        
        
class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppointmentDb
        fields = "__all__"
        read_only_fields = ["id"]
        
    def validate(self, actual_data):
           mob = self.validated_data.get("phone")
           appointment_date = self.validated_data.get("apointment_date")
           
           if AppointmentDb.objects.flter(
               phone=mob, appointment_date=appointment_date).exits():
               
               raise serializers.ValidationError("Already Booked...")
           else:
               return self.validated_data
        
    