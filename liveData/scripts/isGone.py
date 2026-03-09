import time
from datetime import datetime, timedelta,timezone
import django
import os


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "AOSDS.settings")
django.setup()

from liveData.models import PositionReport

def check_and_delete_old_records():
    while True:
        current_time = datetime.now(timezone.utc)
        ten_minutes_ago = current_time - timedelta(minutes=5)


        deleted_count = PositionReport.objects.filter(time_utc__lt=ten_minutes_ago).delete()[0]




        time.sleep(60)

if __name__ == "__main__":
    check_and_delete_old_records()
