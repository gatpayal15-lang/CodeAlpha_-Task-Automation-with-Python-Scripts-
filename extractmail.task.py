# -*- coding: utf-8 -*-
"""
Created on Tue Apr 21 22:43:20 2026

@author: gatpa
"""

import re

def extract_emails(input_file, output_file):
    try:
        with open(input_file, "r") as file:
            data = file.read()

        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]+'
        emails = re.findall(email_pattern, data)

        unique_emails = set(emails)

        with open(output_file, "w") as file:
            for email in unique_emails:
                file.write(email + "\n")

        print("Emails extracted successfully!")
        print("Total unique emails found:", len(unique_emails))

    except FileNotFoundError:
        print("Input file not found.")
    except Exception as e:
        print("Error:", e)

input_file = "input.txt"
output_file = "output.txt"

extract_emails(input_file, output_file)