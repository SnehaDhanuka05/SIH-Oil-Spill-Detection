import json
import os
import time
import django
from websocket import create_connection
from datetime import datetime
from django.utils import timezone
from django.db import connection
from django.db import models
from liveData.models import PositionReport
import logging
from django.db.utils import ProgrammingError
# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "AOSDS.settings")
django.setup()

from liveData.models import PositionReport

def parse_time_utc(time_str):
    time_str = time_str.rsplit(' ', 1)[0]

    dot_index = time_str.find('.')
    if dot_index != -1:
        time_str = time_str[:dot_index + 7] + ' ' + time_str[time_str.index('+'):]


    return datetime.strptime(time_str, "%Y-%m-%d %H:%M:%S.%f %z")



def stream_ais_data():
    PositionReport.objects.all().delete()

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

                position_report, created = PositionReport.objects.update_or_create(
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


                
                time.sleep(0.005)
    except Exception as e:
        logger.error(f"An error occurred in the main loop: {e}")
    finally:
        socket.close()

if __name__ == "__main__":
    stream_ais_data()
