
def first_fit(blocks, processes):
    memory = blocks.copy()
    allocation = [-1] * len(processes)

    for i in range(len(processes)):
        for j in range(len(memory)):
            if memory[j] >= processes[i]:
                allocation[i] = j
                memory[j] -= processes[i]
                break

    return allocation, memory
