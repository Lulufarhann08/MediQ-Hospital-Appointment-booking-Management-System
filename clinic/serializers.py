from rest_framework import serializers
from clinic.models import DoctorDb, AppointmentDb


class DoctorSerializer(serializers.ModelSerializer):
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
        
    def validate(self, validated_data):
        mob = validated_data.get("phone")
        appointment_date = validated_data.get("appointment_date")
           
        if AppointmentDb.objects.filter(
               phone=mob, appointment_date=appointment_date).exists():
               
            raise serializers.ValidationError("Already Booked...")
        else:
            return validated_data
        
    