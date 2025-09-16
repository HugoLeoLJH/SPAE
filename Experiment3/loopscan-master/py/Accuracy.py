import re

# Variables to store data
sendSequence = ""
startInterval = 0
request_numbers = []

# Read s1.log and extract information
with open("D:\\D\\tmp\\data\\s1.log", 'r') as s1_file:
    for line in s1_file:
        if "bitsequence" in line:
            sendSequence = re.search(r'bitsequence\s*=\s*(\S+)', line).group(1)
        if "startInterval" in line:
            startInterval = int(re.search(r'startInterval\s*=\s*(\d+)', line).group(1))

# Read r1.log and process modules
with open("D:\\D\\tmp\\data\\r1.log", 'r') as r1_file:
    module_started = False
    current_module = []

    for line in r1_file:
        line = line.strip()
        
        if "interval=" in line:
            interval = int(re.search(r'interval\s*=\s*(\d+)', line).group(1))
            if not module_started and interval == startInterval:
                module_started = True

        if "requestNum=" in line:
            requestNum = int(re.search(r'requestNum\s*=\s*(\d+)', line).group(1))
            
            # End of a module, process it
            if module_started:
                current_module.append((interval, requestNum))
                request_numbers.extend([req_num for _, req_num in current_module])
                current_module = []  # Clear current module

            # Stop after collecting 512 modules
            if len(request_numbers) >= 512:
                request_numbers = request_numbers[:512]
                break

# Ensure we have 512 values
if len(request_numbers) < 512:
    print("Not enough modules found to compute the receive sequence.")
else:
    request_numbers = request_numbers[:512]
    # Convert request_numbers to bit string
    receiveSequence = ''.join(['1' if num <= 15 else '0' for num in request_numbers])

    # Bitwise comparison
    error_bits = sum(1 for a, b in zip(sendSequence, receiveSequence) if a != b)
    accuracy = (1 - error_bits / 512) * 100

    # Print results
    print(f"Accuracy: {accuracy:.2f}%")
