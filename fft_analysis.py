import numpy as np
import matplotlib.pyplot as plt

# Input signal
input_data = []

with open("input_signal_sine.txt", "r") as f:
    for line in f:
        val = int(line.strip(), 16)

        if val >= 0x8000:
            val -= 0x10000

        input_data.append(val)

input_data = np.array(input_data)

# FFT Input
fft_in = np.abs(np.fft.fft(input_data))

plt.figure(figsize=(8,4))
plt.plot(fft_in[:128])
plt.title("FFT of Input Signal")
plt.xlabel("Frequency Bin")
plt.ylabel("Magnitude")
plt.grid(True)
plt.savefig("input_fft.png")
plt.close()


# Output signal
output_data = []

with open("output_signal.txt", "r") as f:
    for line in f:
        line = line.strip()

        if len(line) >= 4:
            val = int(line[-4:], 16)

            if val >= 0x8000:
                val -= 0x10000

            output_data.append(val)

output_data = np.array(output_data)

# FFT Output
fft_out = np.abs(np.fft.fft(output_data))

plt.figure(figsize=(8,4))
plt.plot(fft_out[:len(fft_out)//2])
plt.title("FFT of FIR Output Signal")
plt.xlabel("Frequency Bin")
plt.ylabel("Magnitude")
plt.grid(True)
plt.savefig("output_fft.png")
plt.close()

print("FFT plots generated successfully!")