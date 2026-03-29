# Crowd Monitoring System (Java + YOLOv8)

## 📌 Overview

This project is a real-time crowd monitoring system that detects and counts people using YOLOv8 and OpenCV.

## 🚀 Features

* Real-time people detection using YOLOv8
* Live webcam processing using OpenCV
* Java GUI displaying live crowd count
* Python-Java integration using file communication

## 🛠 Technologies Used

* Java (Swing GUI)
* Python
* YOLOv8 (Ultralytics)
* OpenCV

## ⚙️ How it works

1. Python detects people using YOLOv8
2. Count is written to `count.txt`
3. Java reads the file and updates GUI

## ▶️ How to Run

1. Run Python:
   python main.py

2. Run Java:
   javac Main.java
   java Main
