
def best_fit(blocks, processes):
    memory = blocks.copy()
    allocation = [-1] * len(processes)

    for i in range(len(processes)):
        best_index = -1

        for j in range(len(memory)):
            if memory[j] >= processes[i]:
                if best_index == -1 or memory[j] < memory[best_index]:
                    best_index = j

        if best_index != -1:
            allocation[i] = best_index
            memory[best_index] -= processes[i]

    return allocation, memory
