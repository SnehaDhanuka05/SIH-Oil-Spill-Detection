from django.db import models

# Create your models here.


class PositionReport(models.Model):
    mmsi = models.BigIntegerField(primary_key=True)
    cog = models.FloatField()
    communication_state = models.IntegerField()
    latitude = models.FloatField()
    longitude = models.FloatField()
    message_id = models.IntegerField()
    navigational_status = models.IntegerField()
    position_accuracy = models.BooleanField()
    raim = models.BooleanField()
    rate_of_turn = models.IntegerField()
    repeat_indicator = models.IntegerField()
    sog = models.FloatField()
    spare = models.IntegerField()
    special_manoeuvre_indicator = models.IntegerField()
    true_heading = models.IntegerField()
    user_id = models.BigIntegerField()
    valid = models.BooleanField()
    ship_name = models.CharField(max_length=50)
    time_utc = models.DateTimeField()

    def __str__(self):
        return f"Position Report for {self.ship_name} (MMSI: {self.mmsi})"

class MajorData(models.Model):
    mmsi = models.BigIntegerField(primary_key=True)
    cog = models.FloatField()
    communication_state = models.IntegerField()
    latitude = models.FloatField()
    longitude = models.FloatField()
    message_id = models.IntegerField()
    navigational_status = models.IntegerField()
    position_accuracy = models.BooleanField()
    raim = models.BooleanField()
    rate_of_turn = models.IntegerField()
    repeat_indicator = models.IntegerField()
    sog = models.FloatField()
    spare = models.IntegerField()
    special_manoeuvre_indicator = models.IntegerField()
    true_heading = models.IntegerField()
    user_id = models.BigIntegerField()
    valid = models.BooleanField()
    ship_name = models.CharField(max_length=50)
    time_utc = models.DateTimeField()

    def __str__(self):
        return f"Major Data {self.ship_name} (MMSI: {self.mmsi})"


class ModelMmsiData(models.Model):
    mmsi = models.ForeignKey(MajorData, on_delete=models.CASCADE, related_name='history')
    data = models.JSONField()
    timestamp = models.DateTimeField(auto_now_add=True)



# class MMSIHistory(models.Model):
#     mmsi = models.CharField(max_length=9, unique=True)
#     data = models.JSONField()
#     timestamp = models.DateTimeField(auto_now_add=True)

#     class Meta:
#         abstract = True

  # Specify a table name if needed
