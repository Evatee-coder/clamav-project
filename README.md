# clamav-project
to build a client scanner using ClamAV, an open-source antivirus.


# ClamAV S3 File Scanner

A Python-based automated antivirus scanning solution that integrates ClamAV with AWS S3 to scan files for malware and viruses, then tags them with scan results.

## 📋 Project Overview

This project implements an automated file scanning system that:
- Downloads files from AWS S3 buckets
- Scans them using ClamAV antivirus engine
- Tags the S3 objects with scan results (CLEAN/INFECTED/ERROR)
- Maintains up-to-date virus definitions through automated updates

## 🚀 Features

- **Automated File Scanning**: Downloads and scans files from S3 buckets
- **Virus Detection**: Uses ClamAV engine with regularly updated virus definitions
- **S3 Integration**: Automatically tags scanned files with results
- **Error Handling**: Robust error handling for scan failures and timeouts
- **Clean Output**: Simple, clean status reporting (CLEAN/INFECTED/ERROR)
- **Automatic Database Updates**: FreshClam daemon updates virus definitions hourly

## 🛠️ Technologies Used

- **Python 3.11**: Main programming language
- **ClamAV**: Open-source antivirus engine
- **FreshClam**: ClamAV database update tool
- **Boto3**: AWS SDK for Python (S3 integration)
- **AWS S3**: Cloud storage for files to be scanned

## 📦 Installation

### Prerequisites
```bash
# Update system packages
sudo apt update

# Install ClamAV and related tools
sudo apt install clamav clamav-daemon clamav-freshclam

# Install Python dependencies
pip install boto3
```

## 🙏 Acknowledgments

- ClamAV open-source antivirus project
- AWS documentation and boto3 library