# -*- coding: utf-8 -*-
"""
Created on Sun Mar 29 17:53:27 2026

@author: user
"""

import pandas as pd

import matplotlib.pyplot as plt

def analyze_power(file_path):
    try:
        # Читаем данные из файла
        df = pd.read_csv(file_path)
        
        # --- Математика через NumPy и Pandas ---
        # Считаем среднее и стандартное отклонение
        mean_val = df['Power'].mean()
        std_val = df['Power'].std()
        
        # Порог аномалии: среднее + 2 сигмы
        threshold = mean_val + 2 * std_val
        
        # Помечаем аномалии (создаем новый столбец)
        df['Is_Anomaly'] = df['Power'] > threshold
        
        # --- Вывод результатов в консоль ---
        print(f"Average consumption: {mean_val:.2f} W")
        print(f"Alarm threshold: {threshold:.2f} W")
        
        anomalies = df[df['Is_Anomaly']]
        if not anomalies.empty:
            print("!!! Anomalies found in the following hours:")
            print(anomalies[['Hour', 'Power']])
        else:
            print("No anomalies were detected.")

        # --- Визуализация через Matplotlib ---
        plt.figure(figsize=(12, 6))
        plt.plot(df['Hour'], df['Power'], marker='o', label='Consum', color='#1f77b4')
        
        # Выделяем аномалии красными точками
        plt.scatter(anomalies['Hour'], anomalies['Power'], color='red', s=100, label='Anomaly', zorder=5)
        
        # Линия порога
        plt.axhline(y=threshold, color='orange', linestyle='--', label='Normal limit')
        
        plt.title('Daily energy consumption analysis', fontsize=15)
        plt.xlabel('Hours')
        plt.ylabel('Power (W)')
        plt.grid(True, alpha=0.3)
        plt.legend()
        plt.show()

    except FileNotFoundError:
        print("Error: File data.csv is not found. Create it in the folder with the script.")

# Запуск программы
analyze_power('data.csv')