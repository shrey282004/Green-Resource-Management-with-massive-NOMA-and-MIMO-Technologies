import math

def optimize(cpu, data, latency_budget, cqi, battery):
    
    # Transmission rate estimation (NOMA style approximation)
    bandwidth = 20  # MHz
    snr = 2 * cqi
    throughput = bandwidth * math.log2(1 + snr)

    # Local execution energy
    local_energy = cpu * 0.002

    # Transmission energy
    tx_energy = data * 0.05

    # Edge compute energy
    edge_energy = cpu * 0.0008

    total_edge_energy = tx_energy + edge_energy

    if total_edge_energy < local_energy and battery < 80:
        decision = "Edge"
    else:
        decision = "Local"

    latency = (data / throughput) * 1000

    energy_saved = max(0, local_energy - total_edge_energy)

    return {
        "decision": decision,
        "latency": round(latency,2),
        "throughput": round(throughput,2),
        "energy_saved": round(energy_saved,2),
        "power": round(tx_energy * 2,2)
    }