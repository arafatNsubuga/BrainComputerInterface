import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
from scipy.fft import fft, fftfreq
import gradio as gr
import time

# Define EEG frequency bands in Hz
bands = {
    'delta': (0.5, 4),
    'theta': (4, 8),
    'alpha': (8, 13),
    'beta': (13, 30),
    'gamma': (30, 100)
}

# Function to extract frequency band powers and compute the power spectrum from EEG signal
def extract_frequency_bands(eeg_signal, sampling_rate):
    windowed_signal = eeg_signal * signal.windows.hamming(len(eeg_signal))  # Apply window
    n = len(windowed_signal)
    fft_values = fft(windowed_signal)
    freq_bins = fftfreq(n, 1 / sampling_rate)
    mask = freq_bins >= 0
    freq_bins = freq_bins[mask]
    fft_values = fft_values[mask]
    power = np.abs(fft_values) ** 2

    band_powers = {}
    for band, (low, high) in bands.items():
        idx = (freq_bins >= low) & (freq_bins < high)
        band_powers[band] = np.mean(power[idx]) if np.any(idx) else 0

    return band_powers, freq_bins, power

# Function to plot power spectrum
def plot_power_spectrum(freq_bins, power):
    plt.figure(figsize=(12, 6))
    plt.plot(freq_bins, power, 'k-', linewidth=1)
    colors = ['b', 'g', 'r', 'c', 'm']
    for (band_name, (low_freq, high_freq)), color in zip(bands.items(), colors):
        idx = (freq_bins >= low_freq) & (freq_bins <= high_freq)
        plt.fill_between(freq_bins[idx], power[idx], alpha=0.3, color=color)
        if np.any(idx):
            plt.text(np.mean([low_freq, high_freq]), np.max(power[idx]), band_name,
                     ha='center', va='bottom')

    plt.xlabel('Frequency (Hz)')
    plt.ylabel('Power (μV²)')
    plt.title('EEG Power Spectrum')
    plt.xlim(0, 50)
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("spectrum_plot.png")
    plt.close()
    return "spectrum_plot.png"

# Determine alert based on dominant band
def determine_alert(band_powers):
    dominant_band = max(band_powers, key=band_powers.get)
    state_alerts = {
        'delta': "You might be asleep or deeply relaxed.",
        'theta': "You may be drowsy or meditative.",
        'alpha': "You're relaxed and calm.",
        'beta': "You're alert and focused.",
        'gamma': "You're in stress."
    }
    return f"Dominant Band: {dominant_band.upper()} — {state_alerts[dominant_band]}"

# Analyze EEG signal from CSV file and generate alert
def analyze_bci(file, channel_index=0, duration_sec=5):
    try:
        df = pd.read_csv(file.name)
        sampling_rate = 250  # Hz
        samples = int(duration_sec * sampling_rate)
        eeg_signal = df.iloc[:samples, channel_index].dropna().values
        band_powers, freq_bins, power = extract_frequency_bands(eeg_signal, sampling_rate)
        plot_path = plot_power_spectrum(freq_bins, power)
        alert_message = determine_alert(band_powers)
        return band_powers, plot_path, alert_message

    except Exception as e:
        return {"Error": str(e)}, None, "No alert"

# Build GUI with Gradio
demo = gr.Interface(
    fn=analyze_bci,
    inputs=[
        gr.File(label="Upload EEG CSV File"),
        gr.Number(label="Channel Index", value=0),
        gr.Number(label="Duration (seconds)", value=5)
    ],
    outputs=[
        gr.JSON(label="Band Powers (μV²)"),
        gr.Image(label="EEG Power Spectrum"),
        gr.Textbox(label="Mental State Alert")
    ],
    title="EEG Biofeedback Interface",
    description="Upload EEG data (CSV), analyze its frequency bands, and receive a real-time mental state alert based on dominant brain wave activity."
)

# Launch GUI
demo.launch()
