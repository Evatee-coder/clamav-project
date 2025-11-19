# Functions

# download the file from bucket

# take an input file, scan it for viruses, and output a report

# update the tag from scan output to the file (original)

# Scanned = true, Result = INFECTED/CLEAN/ERROR

# update the notification system with the scan result

# update the db of clamav

import subprocess
import boto3

bucket = "myawsinitialbucket"
# key = "clean.txt"
key = "dirty.txt"
#destination = "tmp/clean.txt"
destination = "tmp/dirty.txt"

s3 = boto3.client("s3")


def download_file_from_bucket(bucket, key, destination):
    s3.download_file(bucket, key, destination)


def scan_file(filename):
    output = " "

    output = subprocess.run(["clamscan", filename], capture_output=True, text=True)
    # output = scanthefile()
    if output.returncode == 1:
        return "INFECTED: " 
    elif output.returncode == 0:
        return "CLEAN: " 
    else:
        return "ERROR: " 


def tag_file_with_scan_result(bucket, key, tags):
    s3.put_object_tagging(Bucket=bucket, Key=key, Tagging={"TagSet": tags})


download_file_from_bucket(bucket, key, destination)

result = scan_file(destination)

tags = [{"Key": "Scanned", "Value": "True"}, {"Key": "Result", "Value": result}]

tag_file_with_scan_result(bucket, key, tags)
