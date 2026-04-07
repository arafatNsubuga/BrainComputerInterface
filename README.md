# BrainComputerInterface(EEG Biofeedback Interface)

An interactive Brain-Computer Interface (BCI) tool that analyzes EEG signals from CSV files, extracts frequency bands, visualizes the power spectrum, and provides real-time mental state feedback.

---

## Program Overview

This program processes EEG (Electroencephalography) data to identify dominant brainwave patterns and interpret the user's mental state. It uses signal processing techniques such as Fast Fourier Transform (FFT) and provides an intuitive graphical interface built with **Gradio**.

The system classifies brain activity into standard EEG frequency bands and generates meaningful feedback such as whether the user is relaxed, focused, or stressed.

---

##  Importance of the Project

-  **Mental State Awareness**: Helps users understand their cognitive and emotional state  
-  **Healthcare Applications**: Useful in neurofeedback therapy and mental health monitoring  
-  **Educational Tool**: Demonstrates practical applications of signal processing and neuroscience  
-  **BCI Development**: Serves as a foundation for building advanced brain-computer interfaces  
-  **Wellness & Meditation**: Can be used to monitor relaxation and mindfulness states  

---

## Features

- Upload EEG data in CSV format just like the s03.csv file in the program repository 
- Extract and analyze EEG frequency bands:
  - Delta (0.5–4 Hz)  
  - Theta (4–8 Hz)  
  - Alpha (8–13 Hz)  
  - Beta (13–30 Hz)  
  - Gamma (30–100 Hz)  
- Compute power spectrum using FFT  
- Visualize EEG signals with highlighted frequency bands  
- Generate real-time mental state alerts  
- Interactive web interface using Gradio  

---

## How It Works

1. EEG signal is loaded from a CSV file  
2. A Hamming window is applied to reduce spectral leakage  
3. Fast Fourier Transform (FFT) is performed  
4. Power spectrum is computed  
5. Frequency bands are extracted and averaged  
6. The dominant band is identified  
7. A mental state alert is generated based on the dominant band  

---

## Mental State Interpretation

| Band   | Frequency Range | Interpretation                      |
|--------|---------------|------------------------------------|
| Delta  | 0.5–4 Hz      | Deep sleep / deep relaxation       |
| Theta  | 4–8 Hz        | Drowsiness / meditation            |
| Alpha  | 8–13 Hz       | Relaxed and calm                   |
| Beta   | 13–30 Hz      | Alert and focused                  |
| Gamma  | 30–100 Hz     | High activity / stress             |

---



### Developed by : Nsubuga Arafat
