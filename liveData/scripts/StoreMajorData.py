import json
import os
import time
import django
from websocket import create_connection
from datetime import datetime
from django.utils import timezone
from django.db import connection
from django.db import models
from liveData.models import PositionReport,MajorData,ModelMmsiData
import logging
from django.db.utils import ProgrammingError
from django.apps import apps  # Add this import

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "AOSDS.settings")
django.setup()


# def create_mmsi_table(mmsi):
#     table_name = f"mmsi_history_{mmsi}"
#     logger.info(f"Attempting to create table: {table_name}")
#     try:
#         with connection.schema_editor() as schema_editor:
#             # Check if the table already exists
#             if not connection.introspection.table_names().count(table_name):
#                 model = type(f'MMSIHistory_{mmsi}', (models.Model,), {  # Inherit only from models.Model
#                     '__module__': 'liveData.models',  # Ensure the module is set correctly
#                     'Meta': type('Meta', (), {'db_table': table_name}),
#                     'mmsi': models.CharField(max_length=9),  # Define fields
#                     'data': models.JSONField(),
#                     'timestamp': models.DateTimeField(),
#                 })
#                 schema_editor.create_model(model)
#                 logger.info(f"Successfully created table: {table_name}")
#                 return model  # Return the newly created model
#             else:
#                 logger.info(f"Table {table_name} already exists.")
#                 return apps.get_model('liveData', f'MMSIHistory_{mmsi}')  # Use apps.get_model to return the existing model
#     except ProgrammingError as e:
#         logger.error(f"Error creating table for MMSI {mmsi}: {e}")
#         return None
#     except Exception as e:
#         logger.error(f"Unexpected error creating table for MMSI {mmsi}: {e}")
#         return None

def parse_time_utc(time_str):
    time_str = time_str.rsplit(' ', 1)[0]

    dot_index = time_str.find('.')
    if dot_index != -1:
        time_str = time_str[:dot_index + 7] + ' ' + time_str[time_str.index('+'):]


    return datetime.strptime(time_str, "%Y-%m-%d %H:%M:%S.%f %z")

def StoreMajor():
    ModelMmsiData.objects.all().delete()

    socket = create_connection("wss://stream.aisstream.io/v0/stream")


    subscription_message = {
        "Apikey": "b63fc2afc6bf901e65eba23935be362727594c92",
        "BoundingBoxes": [[[18, -98], [30, -80]]],
        "FilterMessageTypes": ["PositionReport"]
    }


    socket.send(json.dumps(subscription_message))



    try:
        while True:
            message = socket.recv()
            ais_data = json.loads(message)

            if ais_data['MessageType'] == 'PositionReport':
                position_data = ais_data['Message']['PositionReport']
                meta_data = ais_data['MetaData']


                time_utc = parse_time_utc(meta_data['time_utc'])
                mmsi = meta_data['MMSI']

                position_report, created = MajorData.objects.update_or_create(
                    mmsi=mmsi,
                    defaults={
                        'cog': position_data['Cog'],
                        'communication_state': position_data['CommunicationState'],
                        'latitude': position_data['Latitude'],
                        'longitude': position_data['Longitude'],
                        'message_id': position_data['MessageID'],
                        'navigational_status': position_data['NavigationalStatus'],
                        'position_accuracy': position_data['PositionAccuracy'],
                        'raim': position_data['Raim'],
                        'rate_of_turn': position_data['RateOfTurn'],
                        'repeat_indicator': position_data['RepeatIndicator'],
                        'sog': position_data['Sog'],
                        'spare': position_data['Spare'],
                        'special_manoeuvre_indicator': position_data['SpecialManoeuvreIndicator'],
                        'true_heading': position_data['TrueHeading'],
                        'user_id': position_data['UserID'],
                        'valid': position_data['Valid'],
                        'ship_name': meta_data['ShipName'].strip(),
                        'time_utc': time_utc,
                    }
                )
                try:
                    ModelMmsiData.objects.create(
                        mmsi = position_report,
                        data = position_data
                    )
                except Exception as e:
                    print(f'could not add mmsihistory: {e}')


                #print(PositionReport.objects.filter(mmsi=mmsi).exists())

                # Check if MMSI exists in PositionReport database
                # if created:
                #     mmsi_models[mmsi] = create_mmsi_table(mmsi)

                #     if mmsi_models[mmsi] is not None:
                #         try:
                #             # Store history data
                #             mmsi_models[mmsi].objects.create(
                #                 mmsi=mmsi,
                #                 data=position_data,
                #                 timestamp=time_utc
                #             )
                #         except Exception as e:
                #             logger.error(f"Error storing history data for MMSI {mmsi}: {e}")
                #     else:
                #         logger.warning(f"Skipping history data for MMSI {mmsi} due to table creation failure")

                
                time.sleep(0.005)
    except Exception as e:
        logger.error(f"An error occurred in the main loop: {e}")
    finally:
        socket.close()

if __name__ == "__main__":
    StoreMajor()
