import threading
from django.shortcuts import render, redirect
from django.http import HttpResponse,JsonResponse
from django.db import connection
from model.runModel import tabahi

 # Import Event here

from.models import PositionReport,MajorData,ModelMmsiData

from liveData.scripts.AisStream import stream_ais_data
from liveData.scripts.isGone import check_and_delete_old_records
from liveData.scripts.StoreMajorData import StoreMajor
from django.apps import apps


ais_thread = None
delete_thread = None
major_thread = None

# Global event to signal threads to stop


# Create your views here.
def home(request):
    global ais_thread, delete_thread, major_thread

    #Start the AIS data streaming if not already running
    if not major_thread:
        major_thread = threading.Thread(target=StoreMajor)
        major_thread.daemon = True
        major_thread.start()

    if not ais_thread:
        ais_thread = threading.Thread(target=stream_ais_data)
        ais_thread.daemon = True
        ais_thread.start()

    # Start the old record deletion if not already running
    if not delete_thread:
        delete_thread = threading.Thread(target=check_and_delete_old_records)
        delete_thread.daemon = True
        delete_thread.start()
    Pos_report = list(PositionReport.objects.values())
    print(Pos_report)
    content={'PRList':Pos_report}
    return render(request, 'map.html',content)

def alert(request):
    Pos_report = list(PositionReport.objects.values())
    print(Pos_report)
    content={'PRList':Pos_report}
    return render(request,'alert.html',content)

def refresh(request):
    return JsonResponse({'alldata':list(PositionReport.objects.values())})

def call_py(request):
    isspill = tabahi()
    return JsonResponse({'isspill':isspill})
