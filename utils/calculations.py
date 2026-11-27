

def calculate_metrics(blocks, processes, allocation, memory):
    total_memory = sum(blocks)
    allocated_memory = 0
    successful = 0

    for i in range(len(processes)):
        if allocation[i] != -1:
            successful += 1
            allocated_memory += processes[i]

    remaining_memory = sum(memory)
    largest_free_block = max(memory) if memory else 0

    memory_utilization = (allocated_memory / total_memory) * 100
    allocation_rate = (successful / len(processes)) * 100

    internal_fragmentation = 0
    external_fragmentation = remaining_memory - largest_free_block

    return {
        "Total Memory": total_memory,
        "Allocated Memory": allocated_memory,
        "Remaining Memory": remaining_memory,
        "Memory Utilization": round(memory_utilization, 2),
        "Successful Allocations": successful,
        "Failed Allocations": len(processes) - successful,
        "Allocation Rate": round(allocation_rate, 2),
        "Internal Fragmentation": internal_fragmentation,
        "Largest Free Block": largest_free_block,
        "External Fragmentation": external_fragmentation
    }
