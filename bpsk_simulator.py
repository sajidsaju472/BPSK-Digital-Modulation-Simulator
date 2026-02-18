import numpy as np
import matplotlib.pyplot as plt

# Step 1: Generate Random Binary Data
num_bits = 100
data = np.random.randint(0, 2, num_bits)

# Step 2: BPSK Modulation
bpsk_signal = 2*data - 1   # 0 -> -1, 1 -> +1

# Step 3: Add Noise
noise = np.random.normal(0, 0.5, num_bits)
received_signal = bpsk_signal + noise

# Step 4: Demodulation
demodulated_data = np.where(received_signal > 0, 1, 0)

# Step 5: Calculate Bit Error Rate
bit_errors = np.sum(data != demodulated_data)
ber = bit_errors / num_bits

print("Original Data:      ", data[:20])
print("Received Data:      ", demodulated_data[:20])
print("Bit Errors:         ", bit_errors)
print("Bit Error Rate:     ", ber)

# Step 6: Plot Signals
plt.figure(figsize=(10,6))

plt.subplot(3,1,1)
plt.title("Original Binary Data")
plt.plot(data[:20])
plt.ylim(-0.5, 1.5)

plt.subplot(3,1,2)
plt.title("BPSK Modulated Signal")
plt.plot(bpsk_signal[:20])

plt.subplot(3,1,3)
plt.title("Received Signal with Noise")
plt.plot(received_signal[:20])

plt.tight_layout()
plt.show()
