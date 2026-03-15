from django.shortcuts import render
from datetime import datetime
import random

task_history = []

def dashboard(request):

    context = {
        "energy": 30,
        "latency": 20,
        "throughput": 25,
        "power": 18,
        "energy_efficiency": 4.5,
        "beamforming_gain": 80,
        "user1_power": 70,
        "user2_power": 30,
        "decision": "Edge",
        "reason": "Default simulation",
        "active_users": 10,
        "tasks_offloaded": len(task_history),
        "tasks": task_history
    }

    return render(request,"dashboard.html",context)



def run_task(request):

    if request.method == "POST":

        cpu = float(request.POST.get("cpu"))
        data = float(request.POST.get("data"))
        latency_budget = float(request.POST.get("latency"))
        cqi = float(request.POST.get("cqi"))
        battery = float(request.POST.get("battery"))

        # Throughput model (NOMA + channel quality)
        throughput = round(10 + cqi * 5 + random.uniform(0,10),2)

        # Transmission power (avoid negative values)
        power = round(max(5, 30 - cqi*1.5),2)

        # Latency estimation
        latency = round((data/throughput)*100 + random.uniform(5,10),2)

        # Energy saving model
        energy_saved = round(cpu*0.05 + cqi*5 + random.uniform(10,30),2)

        # Energy efficiency
        energy_efficiency = round(abs(throughput/power),2)

        # Massive MIMO beamforming gain
        beamforming_gain = round(60 + cqi*2,2)

        # NOMA power allocation
        user1_power = round(random.uniform(40,70),2)
        user2_power = round(100-user1_power,2)

        # Edge vs Cloud decision
        if latency < latency_budget and battery > 20:
            decision = "Edge Server"
        else:
            decision = "Cloud Server"

        # reasoning text
        reason = f"CQI={cqi}, Battery={battery}%, Data={data}MB → {decision} selected"

        task_history.append({
            "cpu":cpu,
            "data":data,
            "latency":latency,
            "energy_saved":energy_saved,
            "throughput":throughput,
            "created":datetime.now().strftime("%H:%M:%S")
        })

        context = {
            "energy":energy_saved,
            "latency":latency,
            "throughput":throughput,
            "power":power,
            "energy_efficiency":energy_efficiency,
            "beamforming_gain":beamforming_gain,
            "user1_power":user1_power,
            "user2_power":user2_power,
            "decision":decision,
            "reason":reason,
            "active_users":random.randint(8,20),
            "tasks_offloaded":len(task_history),
            "tasks":task_history
        }

        return render(request,"dashboard.html",context)

    return dashboard(request)